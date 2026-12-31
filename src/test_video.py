"""Quick self-check of the video logic, without the AI models: python src/test_video.py"""
import tempfile
from pathlib import Path

import cv2
import numpy as np

from video import FRAMES, sample_frames, video_verdict

band = (0.2, 0.8)
assert video_verdict([0.9, 0.9, 0.9], band)[0] == "AI-Manipulated"
assert video_verdict([0.1, 0.1, 0.1], band)[0] == "Real"
assert video_verdict([0.1, 0.9, 0.5], band)[0] == "Not sure"
assert video_verdict([0.1, 0.1, 0.1, 0.1, 0.9], band)[0] != "AI-Manipulated"   # one bad frame is not enough
assert video_verdict([], band)[:2] == ("Not sure", None)                       # no faces at all
assert video_verdict([0.9, 0.9], band)[0] == "Not sure"                        # too few frames

with tempfile.TemporaryDirectory() as folder:
    for length in (5, 100, 401):
        path = Path(folder) / f"{length}.avi"
        writer = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"MJPG"), 25, (64, 48))
        for _ in range(length):
            writer.write(np.zeros((48, 64, 3), np.uint8))
        writer.release()
        frames = sample_frames(path)
        assert min(length, FRAMES) * 0.7 <= len(frames) <= FRAMES, (length, len(frames))
        assert frames[-1][0] >= length / 25 * 0.75, "the end of the video is not covered"

    broken = Path(folder) / "broken.mp4"
    broken.write_bytes(b"not a video")
    try:
        sample_frames(broken)
        raise AssertionError("a broken file was accepted")
    except ValueError:
        pass
print("All video checks passed.")
