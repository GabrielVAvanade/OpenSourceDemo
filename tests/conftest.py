import os
from pathlib import Path

import allure
import pytest
from playwright.sync_api import sync_playwright

from utils.env_loader import get_env


PROJECT_ROOT = Path(__file__).resolve().parents[1]
VIDEOS_DIR = PROJECT_ROOT / "videos"
SCREENSHOTS_DIR = PROJECT_ROOT / "screenshots"


@pytest.fixture(scope="session")
def base_url():
    return get_env("BASE_URL")


@pytest.fixture(scope="session")
def credentials():
    return {
        "username": get_env("ORANGE_USERNAME"),
        "password": get_env("ORANGE_PASSWORD"),
    }


@pytest.fixture(scope="function")
def page():
    headless = get_env("HEADLESS", "true").lower() == "true"

    VIDEOS_DIR.mkdir(exist_ok=True)
    SCREENSHOTS_DIR.mkdir(exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)

        context = browser.new_context(
            viewport={"width": 1440, "height": 900},
            record_video_dir=str(VIDEOS_DIR),
            record_video_size={"width": 1280, "height": 720},
        )

        page = context.new_page()

        yield page

        context.close()
        browser.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture(autouse=True)
def attach_artifacts_on_failure(request, page):
    yield

    test_name = request.node.name.replace("/", "_").replace("\\", "_")

    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        screenshot_path = SCREENSHOTS_DIR / f"{test_name}.png"
        page.screenshot(path=str(screenshot_path), full_page=True)

        allure.attach.file(
            str(screenshot_path),
            name=f"screenshot-{test_name}",
            attachment_type=allure.attachment_type.PNG,
        )

    video = page.video
    if video:
        try:
            video_path = video.path()
            if os.path.exists(video_path):
                allure.attach.file(
                    video_path,
                    name=f"video-{test_name}",
                    attachment_type=allure.attachment_type.WEBM,
                )
        except Exception:
            pass