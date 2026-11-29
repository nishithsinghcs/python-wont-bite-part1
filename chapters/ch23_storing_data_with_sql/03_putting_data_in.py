# Python Won't Bite, Part 1
# Chapter 23: Storing Data with SQL
# 3. Putting Data In

# never do this
# cur.execute(f"SELECT * FROM sales WHERE region = '{user_input}'")

# do this
# cur.execute("SELECT * FROM sales WHERE region = ?", (user_input,))
