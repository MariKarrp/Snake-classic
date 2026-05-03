
from tkinter import *
import random 

class Snake: 

	def __init__(self): 
		self.body_size = 2 
		self.coordinates = [] 
		self.squares = [] 

		for i in range(0, 2): 
			self.coordinates.append([0, 0]) 

		for x, y in self.coordinates: 
			square = canvas.create_rectangle(
				x, y, x + 20, y + 20, 
					fill="#00851c", tag="snake") 
			self.squares.append(square) 

class Food: 

	def __init__(self): 

		x = random.randint(0, 
				(1500 / 20)-1) * 20 
		y = random.randint(0, 
				(600 / 20) - 1) * 20 

		self.coordinates = [x, y] 

		canvas.create_oval(x, y, x + 20, y +
						20, fill="red", tag="food") 

def next_turn(snake, food): 

	x, y = snake.coordinates[0] 

	if direction == "up": 
		y -= 20 
	elif direction == "down": 
		y += 20 
	elif direction == "left": 
		x -= 20 
	elif direction == "right": 
		x += 20 

	snake.coordinates.insert(0, (x, y)) 

	square = canvas.create_rectangle( 
		x, y, x + 20, 
				y + 20, fill="#00851c") 

	snake.squares.insert(0, square) 

	if x == food.coordinates[0] and y == food.coordinates[1]: 

		global score 

		score += 1

		label.config(text="Счет:{}".format(score)) 

		canvas.delete("food") 

		food = Food() 

	else: 

		del snake.coordinates[-1] 

		canvas.delete(snake.squares[-1]) 

		del snake.squares[-1] 

	if check_collisions(snake): 
		game_over() 

	else: 
		window.after(100, next_turn, snake, food) 

def change_direction(new_direction): 

	global direction 

	if new_direction == 'left': 
		if direction != 'right': 
			direction = new_direction 
	elif new_direction == 'right': 
		if direction != 'left': 
			direction = new_direction 
	elif new_direction == 'up': 
		if direction != 'down': 
			direction = new_direction 
	elif new_direction == 'down': 
		if direction != 'up': 
			direction = new_direction 

def check_collisions(snake): 

	x, y = snake.coordinates[0] 

	if x < 0 or x >= 1500: 
		return True
	elif y < 0 or y >= 600: 
		return True

	for body_part in snake.coordinates[1:]: 
		if x == body_part[0] and y == body_part[1]: 
			return True

	return False

def game_over(): 

	canvas.delete(ALL) 
	canvas.create_text(canvas.winfo_width()/2, 
					canvas.winfo_height()/2, 
					font=('times new roman', 75), 
					text="Игра окончена", fill="red", 
					tag="gameover") 
window = Tk() 
window.title('Проект: Змейка!') 
score = 0
direction = 'down'

label = Label(window, text="Счет:{}".format(score), 
			font=('times new roman', 20)) 
label.pack() 

canvas = Canvas(window, bg="#4ea363", 
				height=600, width=1500) 
canvas.pack() 

window.update() 

window_width = window.winfo_width() 
window_height = window.winfo_height() 
screen_width = window.winfo_screenwidth() 
screen_height = window.winfo_screenheight() 

x = int((screen_width/2) - (window_width/2)) 
y = int((screen_height/2) - (window_height/2)) 

window.geometry(f"{window_width}x{window_height}+{x}+{y}") 

window.bind('<Left>', 
			lambda event: change_direction('left')) 
window.bind('<Right>', 
			lambda event: change_direction('right')) 
window.bind('<Up>', 
			lambda event: change_direction('up')) 
window.bind('<Down>', 
			lambda event: change_direction('down')) 

snake = Snake() 
food = Food() 

next_turn(snake, food) 

window.mainloop() 


