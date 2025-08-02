# Car Cleaning Agent

This project is a Telegram bot for managing car cleaning appointments. It allows users to schedule appointments, receive reminders, and manage customer data.

## Project Structure

```
car-cleaning-agent
├── app
│   ├── main.py                 # Entry point for the Telegram bot
│   ├── scheduler.py            # Booking logic for the car cleaning service
│   └── reminders.py            # Sends email reminders to customers
├── data
│   ├── customers.xlsx          # Customer data in Excel format
│   └── appointments.db         # SQLite database for appointment details
└── requirements.txt            # Project dependencies
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd car-cleaning-agent
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Configure the bot token and other settings in `main.py`.

## Usage Guidelines

- Run the bot using:
  ```
  python app/main.py
  ```

- Users can interact with the bot to schedule appointments and receive reminders.

## Additional Information

For any issues or feature requests, please open an issue in the repository.