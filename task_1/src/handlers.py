import time
from uuid import uuid4

def get_required_command(request_queue):
    queue_size = request_queue.qsize()

    if request_queue.full():
        promt = "The queue is currently full. Press 's' to start process the request or 'q' to exit: "
    elif request_queue.empty():
        promt = "The queue is currently empty. Press 'a' to add the request or 'q' to exit: "
    else: 
        promt = (f"There are {queue_size} requests in the queue. "
        "Press 'a' to add the request, 's' to start process the request, or 'q' to exit: ")
    
    return input(promt)


def normalize_input(user_input):
    return user_input.strip().lower()

def generate_request(request_queue):
    if request_queue.full():
        print("The queue is full. Cannot add more requests.")
        return
    
    request_id = str(uuid4())
    request_queue.put(request_id)
    print(f"Request {request_id} added to the queue.")

def process_request(request_queue):
    if request_queue.empty():
        print("The queue is empty. No requests to process.")   
        return
    
    request_id = request_queue.get()
    print(f"Processing request {request_id}...")
    time.sleep(2)

    queue_size = request_queue.qsize()
    queue_size_message = (f"There are {queue_size} requests left in the queue" 
                          if  queue_size > 0 
                          else "The queue is empty")
    
    print(f"Request {request_id} has been processed. {queue_size_message}.")