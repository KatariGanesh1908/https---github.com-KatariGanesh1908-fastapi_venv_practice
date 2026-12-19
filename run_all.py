
import subprocess
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

SERVERS = [
    (8000, "venv1", "app"),
    (8001, "venv2", "app2"),
    (8002, "venv3", "app3"),
    (8003, "venv4", "app4"),
    (8004, "venv5", "app5"),
]

processes = []


def stop_all():
    print("\nStopping all servers...")

    for process in processes:
        if process.poll() is None:
            process.terminate()

    for process in processes:
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()

    print("All servers stopped.")


def main():
    for port, environment, module in SERVERS:

        python = (
            BASE_DIR
            / environment
            / "Scripts"
            / "python.exe"
        )

        if not python.exists():
            raise FileNotFoundError(
                f"Python not found: {python}"
            )

        command = [
            str(python),
            "-m",
            "uvicorn",
            f"{module}:app",
            "--host",
            "127.0.0.1",
            "--port",
            str(port)
        ]

        process = subprocess.Popen(
            command,
            cwd=BASE_DIR
        )

        processes.append(process)

        print(
            f"Started {environment} "
            f"on port {port} | PID: {process.pid}"
        )

    print("\nAll five servers launched.")
    print("Press CTRL+C to stop all servers.")

    while True:
        time.sleep(1)

        for (port, _, _), process in zip(
            SERVERS, processes
        ):
            if process.poll() is not None:
                raise RuntimeError(
                    f"Server on port {port} exited."
                )


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\nShutdown requested.")

    except Exception as error:
        print(f"ERROR: {error}")

    finally:
        stop_all()
