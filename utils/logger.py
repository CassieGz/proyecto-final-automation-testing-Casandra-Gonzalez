import logging
import pathlib
from datetime import datetime

logs_dir =pathlib.Path("logs")
logs_dir.mkdir(exist_ok=True)

#capturo la fecha y la paso a formato string
timestamp = datetime.now().strftime("%d%m%Y_%H%M%S")

logging.basicConfig(
    filename = logs_dir / f"log_{timestamp}.log",
    level= logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s - %(message)s",  #define fecha y h del evento
    force= True
)

logger = logging.getLogger("talento_tech")