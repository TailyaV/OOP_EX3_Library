import GUI
from Library import *
import logging

if __name__ == "__main__":
        logging.basicConfig(
            filename='library_status.log',
            level=logging.INFO,
            filemode='w',
            format='%(message)s'
        )
        logger = logging.getLogger(__name__)
        lib = Library()
        GUI.GUI(lib)