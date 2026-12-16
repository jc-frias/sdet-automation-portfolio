from pytest_html import extras
from appium import webdriver
from appium.options.android import UiAutomator2Options
import pytest
import os
import subprocess

from selenium.common import TimeoutException


@pytest.fixture
def driver():
    options = UiAutomator2Options().load_capabilities({
        'platformName': 'Android',
        'automationName': 'uiautomator2',
        'deviceName': 'CelularADB',
        'appPackage': 'com.saucelabs.mydemoapp.android',
        'appActivity': 'com.saucelabs.mydemoapp.android.view.activities.SplashActivity',
        'forceAppLaunch': True
    })

    driver_instance = webdriver.Remote('http://127.0.0.1:4723', options=options)

    try:
        subprocess.run(["adb", "logcat", "-c"])
    except Exception:
        print("Logcat could not be cleared.")

    yield driver_instance  # Cede el control a la prueba
    driver_instance.quit()  # Limpieza garantizada

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs["driver"]
        file_name = f"{item.name}.png"
        os.makedirs("Screenshot_Tests", exist_ok=True)
        path = os.path.join("Screenshot_Tests", file_name)
        driver.save_screenshot(path)

        screenshot_base64 = driver.get_screenshot_as_base64()
        extra_items = getattr(report, "extras", [])
        extra_items.append(extras.png(screenshot_base64))
        report.extras = extra_items

        print(f"Screenshot saved in {path}")

        try:
            result = subprocess.run(["adb", "logcat", "-d"], capture_output=True, text=True, encoding="utf-8", errors="replace")
            log_name = f"{item.name}.log"
            log_path = os.path.join("Screenshot_Tests", log_name)
            with open(log_path, "w", encoding="utf-8") as file:
                file.write(result.stdout)
            print(f"Logs saved in {log_path}")
        except Exception:
            print("Logcat could not be saved.")

