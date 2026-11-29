# Python Won't Bite, Part 1
# Chapter 10: Loops (for and while)
# Your Turn â€” 3. Squares, the short way

squares = [n * n for n in range(1, 11)]
even_squares = [s for s in squares if s % 2 == 0]

print("squares:", squares)
print("even squares:", even_squares)
