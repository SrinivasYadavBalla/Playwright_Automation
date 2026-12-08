import pytest
from playwright.sync_api import expect


FRAME_CONTENT = """
<label for="name">Name</label>
<input id="name">
<button id="save" onclick="document.getElementById('status').textContent = document.getElementById('name').value">Save</button>
<p id="status" role="status"></p>
"""


@pytest.fixture
def iframe_page(page):
    page.goto("about:blank")
    page.set_content(
        '<iframe title="Contact form"></iframe>'
        '<iframe title="Shipping form"></iframe>'
    )

    for title in ("Contact form", "Shipping form"):
        page.locator(f'iframe[title="{title}"]').evaluate(
            "(frame, content) => frame.srcdoc = content",
            FRAME_CONTENT,
        )

    return page


def test_fill_and_submit_form_inside_iframe(iframe_page):
    form = iframe_page.frame_locator('iframe[title="Contact form"]')

    form.get_by_label("Name").fill("Alex")
    form.get_by_role("button", name="Save").click()

    expect(form.get_by_role("status")).to_have_text("Alex")


def test_frame_locator_targets_the_selected_iframe(iframe_page):
    shipping_form = iframe_page.frame_locator('iframe[title="Shipping form"]')
    contact_form = iframe_page.frame_locator('iframe[title="Contact form"]')

    shipping_form.get_by_label("Name").fill("Taylor")

    expect(shipping_form.get_by_label("Name")).to_have_value("Taylor")
    expect(contact_form.get_by_label("Name")).to_have_value("")
