import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from inspect_film import measure, run, validate, passes


class Inspection(unittest.TestCase):
    def setUp(self):
        self.video = dict(index=0, codec_type="video", width=1080, height=1920)
        self.info = dict(format=dict(duration="59.999999"), streams=[self.video])

    def test_boundary(self):
        self.assertGreater(measure(self.info,"silent","9:16")["headroom_seconds"],0)
        for seconds in ("60.000","60.001","0"):
            self.info["format"]["duration"]=seconds
            with self.assertRaises(ValueError):
                measure(self.info,"silent","9:16")

    def test_tail(self):
        self.info["streams"].append(dict(codec_type="audio",duration_ts=2880000,time_base="1/48000"))
        with self.assertRaisesRegex(ValueError,"Trim"):
            measure(self.info,"narrated","9:16")

    def test_orientation(self):
        self.video.update(side_data_list=[dict(rotation=-90)])
        measure(self.info,"silent","16:9")
        with self.assertRaises(ValueError):
            measure(self.info,"silent","9:16")

    def test_audio(self):
        for mode in ["dialogue","narrated","visual"]:
            with self.assertRaisesRegex(ValueError,"Audio"):
                measure(self.info,mode,"9:16")
        self.info["streams"].append(dict(codec_type="audio"))
        with self.assertRaises(ValueError):
            measure(self.info,"silent","9:16")

    def test_coverage(self):
        actual=dict(mode="visual",duration_ms=1000)
        items={k:dict(method="fixture",observations=k+" simulated",status="complete",
                      intervals_ms=[[0,500],[500,1000]]) for k in passes("visual")}
        data=dict(technical=actual,passes=items,open_issues=[])
        validate(data,actual)
        with self.assertRaises(ValueError):
            validate(data,dict(actual,sha256="new"))
        items["sound"]["intervals_ms"]=[[0,500],[501,1000]]
        with self.assertRaisesRegex(ValueError,"Gap"):
            validate(data,actual)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),"Needs FFmpeg")
    def test_offline(self):
        with tempfile.TemporaryDirectory() as d:
            movie=Path(d)/"fixture.mp4"
            record=Path(d)/"review.json"
            subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i","testsrc2=s=90x160:d=1",
                            "-c:v","mpeg4",str(movie)],check=True)
            run("start",movie,record,"silent")
            self.assertEqual(set(json.loads(record.read_text())["passes"]),{"picture","combined"})
            with self.assertRaises(FileExistsError):
                run("start",movie,record,"silent")
            with self.assertRaisesRegex(ValueError,"Incomplete"):
                run("check",movie,record)
