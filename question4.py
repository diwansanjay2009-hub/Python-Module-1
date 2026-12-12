# Read two integers from the user
real_part = int(input("Enter the real part (integer): "))
imag_part = int(input("Enter the imaginary part (integer): "))

# Create a complex number
complex_num = complex(real_part, imag_part)

# Print the complex number and its parts
print("Complex number:", complex_num)
print("Real part:", complex_num.real)
print("Imaginary part:", complex_num.imag)
