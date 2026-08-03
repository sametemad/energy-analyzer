name = input("Enter your name: ")
energy = int(input("Enter your energy (0-100): "))

if energy > 100 or energy < 0:
    print("Invalid input ❌ (0-100 only)")
elif energy > 80:
    print(f"{name}, you're on FIRE 🔥")
elif energy > 50:
    print(f"{name}, you're Ready 🚀")
elif energy > 20:
    print(f"{name}, you're Low ⚠️")
else:
    print(f"{name}, you need Rest 😴")