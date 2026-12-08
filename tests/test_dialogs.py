import pytest
from playwright.sync_api import expect


@pytest.fixture
def dialog_page(page):
    page.goto("about:blank")
    page.set_content(
        """
        <button onclick="alert('Alert message')">Show alert</button>
        <button onclick="document.getElementById('result').textContent =
            confirm('Confirm action?') ? 'confirmed' : 'dismissed'">
            Show confirm
        </button>
        <button onclick="const answer = prompt('Your name?', 'Guest');
            document.getElementById('result').textContent =
            answer === null ? 'cancelled' : answer">
            Show prompt
        </button>
        <p id="result"></p>
        """
    )
    return page


def test_accept_alert_dialog(dialog_page):
    with dialog_page.expect_event("dialog") as dialog_info:
        dialog_page.once("dialog", lambda dialog: dialog.accept())
        dialog_page.get_by_role("button", name="Show alert").click()

    dialog = dialog_info.value
    assert dialog.type == "alert"
    assert dialog.message == "Alert message"


def test_accept_confirm_dialog(dialog_page):
    with dialog_page.expect_event("dialog") as dialog_info:
        dialog_page.once("dialog", lambda dialog: dialog.accept())
        dialog_page.get_by_role("button", name="Show confirm").click()

    dialog = dialog_info.value
    assert dialog.type == "confirm"
    assert dialog.message == "Confirm action?"

    expect(dialog_page.locator("#result")).to_have_text("confirmed")


def test_dismiss_confirm_dialog(dialog_page):
    with dialog_page.expect_event("dialog") as dialog_info:
        dialog_page.once("dialog", lambda dialog: dialog.dismiss())
        dialog_page.get_by_role("button", name="Show confirm").click()

    dialog = dialog_info.value
    assert dialog.type == "confirm"

    expect(dialog_page.locator("#result")).to_have_text("dismissed")


def test_enter_text_in_prompt_dialog(dialog_page):
    with dialog_page.expect_event("dialog") as dialog_info:
        dialog_page.once("dialog", lambda dialog: dialog.accept("Srinivas"))
        dialog_page.get_by_role("button", name="Show prompt").click()

    dialog = dialog_info.value
    assert dialog.type == "prompt"
    assert dialog.default_value == "Guest"

    expect(dialog_page.locator("#result")).to_have_text("Srinivas")
