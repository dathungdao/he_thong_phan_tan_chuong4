import grpc
import calculator_pb2
import calculator_pb2_grpc

def run():
    channel = grpc.insecure_channel('localhost:50051')

    stub = calculator_pb2_grpc.CalculatorStub(channel)

    response = stub.Subtract(
        calculator_pb2.TwoNumbers(a=30, b=6),
        timeout=2.0      
    )


    print("Kết quả:", response.value)

if __name__ == "__main__":
    run()