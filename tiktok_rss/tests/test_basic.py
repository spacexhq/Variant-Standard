import unittest
from unittest.mock import patch, MagicMock
from tiktok_rss.main import generate_user_feed

class TestTikTokRSS(unittest.TestCase):
    
    @patch('tiktok_rss.main.fetch_user_videos')
    @patch('tiktok_rss.main.generate_rss')
    def test_flow(self, mock_gen, mock_fetch):
        # Mock data
        mock_fetch.return_value = ({'nickname': 'test'}, [MagicMock()])
        
        # Run
        import asyncio
        asyncio.run(generate_user_feed("test_user"))
        
        # Assert
        mock_fetch.assert_called_with("test_user")
        mock_gen.assert_called()

if __name__ == '__main__':
    unittest.main()
