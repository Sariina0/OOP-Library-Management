from unittest.mock import Mock, patch



send_email = Mock()

send_email("Sarina", "Welcome to Library!")

print(send_email.called)
print(send_email.call_count)
print(send_email.call_args)



get_book_price = Mock(return_value=250)

print(get_book_price())



send_email.reset_mock()

print(send_email.called)
print(send_email.call_count)



get_prices = Mock(side_effect=[100, 200, 300])

print(get_prices())
print(get_prices())
print(get_prices())



find_book = Mock(
    side_effect=ValueError("Book not found")
)

try:
    find_book(999)
except ValueError as error:
    print(error)



def send_notification(username, message):
    print(f"Sending notification to {username}: {message}")
    return True



@patch("__main__.send_notification")
def test_send_notification(mock_notification):

    mock_notification.return_value = True

    result = send_notification("Sarina", "Welcome!")

    print("Result:", result)

    mock_notification.assert_called_once_with(
        "Sarina",
        "Welcome!"
    )

    print("Notification mocked successfully.")


test_send_notification()



with patch("__main__.send_notification") as mock_notification:

    mock_notification.return_value = False

    result = send_notification(
        "Sarina",
        "Your book is ready!"
    )

    print("Result:", result)

    mock_notification.assert_called_once()

    print("Context manager patch completed.")



result = send_notification(
    "Sarina",
    "Real notification"
)

print("Original result:", result)