"""One command for the model-free groundwork: python3 src/run_groundwork.py (from the repository root)."""
import subprocess, sys
import build_learned_corpus_ids  # noqa: F401  (runs on import)
import s1_physical, s2_wages, s3_activity_wages, s4_labels

for step in (s1_physical, s2_wages, s3_activity_wages, s4_labels):
    step.build()
    print("built", step.__name__)
sys.exit(subprocess.run([sys.executable, "src/checks.py"]).returncode)
