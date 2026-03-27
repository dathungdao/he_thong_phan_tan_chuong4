import grpc
from concurrent import futures
import calculator_pb2
import calculator_pb2_grpc

class CalculatorServicer(calculator_pb2_grpc.CalculatorServicer):

    def Add(self, request, context):
        result = request.a + request.b
        return calculator_pb2.Result(value=result)
    def Subtract(self, request, context):
        return calculator_pb2.Result(value=request.a - request.b)

    def Multiply(self, request, context):
        return calculator_pb2.Result(value=request.a * request.b)

    def Divide(self, request, context):
        if request.b == 0:
            context.set_code(grpc.StatusCode.INVALID_ARGUMENT)
            context.set_details("Division by zero")
            return calculator_pb2.Result()
        return calculator_pb2.Result(value=request.a / request.b)

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    calculator_pb2_grpc.add_CalculatorServicer_to_server(
        CalculatorServicer(), server
    )

    server.add_insecure_port('[::]:50051')
    server.start()

    print("Server đang chạy tại port 50051...")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()