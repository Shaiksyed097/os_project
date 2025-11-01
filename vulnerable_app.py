import sys
def vulnerable_function(data):
    buffer = bytearray(64)
    buffer[:len(data)] = data  # overflow
    return buffer
if __name__ == "__main__":
    try:
        input_data = sys.stdin.buffer.read()
        vulnerable_function(input_data)
        print("OK")
    except:
        print("CRASHED")
        sys.exit(1)
