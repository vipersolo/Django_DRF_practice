import time

class RequestTimeMiddleWare:

    def __init__(self,get_response):
        self.get_response = get_response
        print("MiddleWare has been initialized.")


    def __call__(self,request):

        start_time = time.time()

        print(f"request recived : {request.path}")

        response = self.get_response(request)

        end_time = time.time()

        duration = end_time - start_time

        print(f"request Completed.")

        print(f"Time taken for response: {duration} ")

        return response
