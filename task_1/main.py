from queue import Queue
from src.handlers import get_required_command, normalize_input, generate_request, process_request
from src.decorators import errors_handler

@errors_handler
def main():
    request_queue = Queue(maxsize=10)
    print("Welcome to the requests queue processor!")

    while True:
        user_input = get_required_command(request_queue)
        command = normalize_input(user_input)

        match command:
            case 'q':
                print("Exiting the program. Goodbye!")
                break

            case 'a':
                generate_request(request_queue)

            case 's':
                process_request(request_queue)

            case _:
                print("Invalid command. Please, try again.")
            


    


if __name__ == "__main__":
    main()
