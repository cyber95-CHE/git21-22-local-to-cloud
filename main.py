# Hello from local Git repo
def greet(name: str) -> str:
    return f"Hello, {name}! Pushed via SSH."

if __name__ == "__main__":
    print(greet("GitHub"))
