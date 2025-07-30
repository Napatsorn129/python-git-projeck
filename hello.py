def say_hello(name):
    import config

    def say_hello_inner():
        print(f"Hello, {name} from {config.APP_NAME}!") 
        #... ส่วนที่เหลือเหมือนเดิม

def greet_user():
    name = input("Please enter your name: ")
    say_hello(name)

if __name__ == "__main__":
    greet_user()
