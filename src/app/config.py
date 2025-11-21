"""
Configuration settings for CreaGucin.aiX
"""

class Config:
    # App Information
    APP_NAME = "CreaGucin.aiX"
    APP_VERSION = "0.1"
    
    # UI Settings
    PRIMARY_COLOR = "#6200EE"
    SECONDARY_COLOR = "#03DAC6"
    THEME_STYLE = "Dark"  # "Light" or "Dark"
    
    # Storage Paths
    DATABASE_PATH = "data/database/creagucin.db"
    MEDIA_ORIGINAL_PATH = "data/media/original/"
    MEDIA_COMPRESSED_PATH = "data/media/compressed/"
    MEDIA_THUMBNAILS_PATH = "data/media/thumbnails/"
    TEMP_PATH = "data/temp/"
    
    # Compression Settings
    DEFAULT_IMAGE_QUALITY = 85
    DEFAULT_VIDEO_QUALITY = 75
    MAX_COMPRESSION_TIME = 10  # seconds
    
    # ML Settings
    ENABLE_ON_DEVICE_ML = True
    ENABLE_CLOUD_PROCESSING = False
    
    # Security
    ENCRYPTION_ENABLED = True
    
    # Cloud Sync
    CLOUD_SYNC_ENABLED = False
    CLOUD_PROVIDER = "AWS"  # "AWS", "Azure", "GCP"
