import unittest
from unittest.mock import patch

from Log_decorator import log_action, log_message


class MyTestCase(unittest.TestCase):
    @patch('Log_decorator.logger')
    def test_log_action_success_message(self, mock_logger):
        result = log_action("Test successful log action")
        self.assertTrue(result)
        mock_logger.info.assert_called_with("- Test successful log action")

    @patch('Log_decorator.logger')
    def test_function_call_non_return(self, mock_logger):
        @log_message
        def sample_func():
            return "Non-tuple result"
        result = sample_func()
        self.assertEqual(result, "Non-tuple result")
        mock_logger.info.assert_not_called()

    @patch('Log_decorator.logger')
    def test_with_two_elements(self, mock_logger):
        @log_message
        def sample_func():
            return True, "Two element tuple message"
        result = sample_func()
        self.assertTrue(result)
        mock_logger.info.assert_called_with("- Two element tuple message")

    @patch('Log_decorator.logger')
    def test_with_three_elements_and_action(self, mock_logger):
        @log_message
        def sample_func():
            return True, "Three element message", lambda: "Action executed"
        result = sample_func()
        self.assertTrue(result)
        mock_logger.info.assert_called_with("- Three element message")


    @patch('Log_decorator.logger')
    def test_with_three_elements_uncallable_action(self, mock_logger):
        @log_message
        def sample_func():
            return True, "Three element message", "Non-callable action"
        result = sample_func()
        self.assertEqual(result, "Non-callable action")
        mock_logger.info.assert_called_with("- Three element message")


if __name__ == '__main__':
    unittest.main()
