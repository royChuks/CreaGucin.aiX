"""
Main application class for CreaGucin.aiX
"""
from kivymd.app import MDApp
from kivymd.uix.screenmanager import MDScreenManager
from src.app.config import Config
from src.ui.screens.home_screen import HomeScreen
from src.ui.screens.capture_screen import CaptureScreen
from src.ui.screens.gallery_screen import GalleryScreen
from src.ui.screens.compress_screen import CompressScreen
from src.ui.screens.insights_screen import InsightsScreen
from src.ui.screens.settings_screen import SettingsScreen


class CreaGucinApp(MDApp):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.title = Config.APP_NAME
        self.theme_cls.primary_palette = "Purple"
        self.theme_cls.theme_style = Config.THEME_STYLE
        
    def build(self):
        """Build the app UI"""
        # Create screen manager
        self.screen_manager = MDScreenManager()
        
        # Add screens
        self.screen_manager.add_widget(HomeScreen(name='home'))
        self.screen_manager.add_widget(CaptureScreen(name='capture'))
        self.screen_manager.add_widget(GalleryScreen(name='gallery'))
        self.screen_manager.add_widget(CompressScreen(name='compress'))
        self.screen_manager.add_widget(InsightsScreen(name='insights'))
        self.screen_manager.add_widget(SettingsScreen(name='settings'))
        
        return self.screen_manager
