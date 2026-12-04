"""한 번에 빌드: check_sync -> check_data -> gen_share -> check_share (하나라도 실패하면 멈춤)
사용: python tools/build_all.py"""
import subprocess, sys, pathlib
T = pathlib.Path(__file__).parent
for name in ["check_sync.py", "check_data.py", "gen_share.py", "check_share.py"]:
    print(f"\n=== {name} ===", flush=True)
    r = subprocess.run([sys.executable, str(T / name)])
    if r.returncode != 0:
        print(f"\n중단: {name} 실패 (코드 {r.returncode})")
        sys.exit(r.returncode)
print("\n모든 단계 통과. 배포: firebase deploy --only hosting")
