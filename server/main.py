import time
import os
import sys
import signal

# Add root folder to sys path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from common.logger import setup_logger
from server.socket_server import SocketServer

def main():
    # Setup standard logger
    logger = setup_logger("server")

    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", "8081"))
    default_mode = "websocket" if (os.environ.get("RENDER") or os.environ.get("PORT")) else "tcp"
    mode = os.environ.get("SERVER_MODE", default_mode).strip().lower()

    logger.info(f"Initializing Talks Server (mode={mode}, host={host}, port={port})...")

    server = SocketServer(host=host, port=port, mode=mode)
    
    if not server.start():
        logger.error("Failed to start server. Exiting.")
        sys.exit(1)

    stop_event = False

    def _handle_signal(signum, frame):
        nonlocal stop_event
        logger.info(f"Signal {signum} received. Shutting down...")
        stop_event = True

    signal.signal(signal.SIGTERM, _handle_signal)
    signal.signal(signal.SIGINT, _handle_signal)

    logger.info("Server is running. Press Ctrl+C to terminate.")
    
    try:
        while not stop_event:
            time.sleep(1)
    except KeyboardInterrupt:
        logger.info("Keyboard interrupt received.")
    finally:
        server.stop()
        logger.info("Main server thread terminated.")

if __name__ == "__main__":
    main()
