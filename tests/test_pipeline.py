import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agents.image_analyzer import image_analyzer


def create_test_state():
    """Returns a sample pipeline state for testing."""
    return {
        "user_prompt": "Test video",
        "images": [],
        "image_analysis": [],
        "video_intent": {},
        "storyboard": [],
        "remotion_script": "",
        "compile_error": None,
        "retry_count": 0,
        "output_video": ""
    }


def test_images_folder_exists():
    """Check that the images folder exists."""
    assert os.path.exists("images")


def test_agents_folder_exists():
    """Check that the agents folder exists."""
    assert os.path.exists("agents")


def test_remotion_folder_exists():
    """Check that the remotion folder exists."""
    assert os.path.exists("remotion")


def test_output_folder_exists():
    """Check that the output folder exists."""
    assert os.path.exists("output")


def test_main_file_exists():
    """Check that main.py exists."""
    assert os.path.exists("main.py")


def test_image_analyzer_returns_dictionary():
    """Check that image_analyzer returns a dictionary."""

    state = create_test_state()

    result = image_analyzer(state)

    assert isinstance(result, dict)


def test_image_analyzer_contains_image_analysis():
    """Check that image_analysis key exists after execution."""

    state = create_test_state()

    result = image_analyzer(state)

    assert "image_analysis" in result


def test_state_contains_required_keys():
    """Check that the state contains all required keys."""

    state = create_test_state()

    required_keys = [
        "user_prompt",
        "images",
        "image_analysis",
        "video_intent",
        "storyboard",
        "remotion_script",
        "compile_error",
        "retry_count",
        "output_video"
    ]

    for key in required_keys:
        assert key in state