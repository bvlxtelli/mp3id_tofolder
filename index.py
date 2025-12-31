import mutagen
import os
import shutil
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

def process():
    
    DIR = 'music'
    os.makedirs(DIR, exist_ok=True)

    for i in os.listdir(DIR):
        
        logger.info(f"Processing file: {i}")
        
        try:
            x = mutagen.File(os.path.join(DIR, i))
            
            if 'TPE1' not in x or 'TALB' not in x:
                logger.warning(f"File {i} is missing required tags. Skipping.")
                continue
            
            logger.info(f"File {i} found! Processing tags...")
            
            artist = x['TPE1'].text[0].replace("/","-")
            album = x['TALB'].text[0].replace("/","-")

            logger.info(f"File {i} with the artist: {artist} and album: {album} tags processed!")

            invalid_chars = '<>:"\\|?*'

            logger.info(f"Sanitizing artist and album names for file {i}...")

            for c in invalid_chars:
                artist = artist.replace(c,"")
                album = album.replace(c,"")

            logger.info(f"Sanitized names - Artist: {artist}, Album: {album}")
            logger.info(f"Creating directories and moving file {i}...")

            destiny = os.path.join(DIR, f"{artist}", f"{album}")

            logger.info(f"Destination path for file {i}: {destiny}")

            os.makedirs(destiny, exist_ok=True)

            logger.info(f"Moving file {i} to {destiny}...")

            try:
                shutil.move(os.path.join(DIR, i), destiny)
            except Exception as e:
                logger.error(f"Error moving file {i} to {destiny}: {e}")
                continue

            logger.info(f"File {i} moved successfully to {destiny}!")

        except Exception as e:
            logger.error(f"Error processing file {i}: {e}")

process()