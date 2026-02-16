from rich.console import Console
import json
import os

console = Console()

console.print(f"{' '*2}The Studemt Performance And Fee Tracker", style="yellow bold")

class App:
	def __init__(self, _student_name, _score, _fee_status):
		self._std_name = _student_name
		self._score = _score
		self._status = _fee_status
		self._grade = ""
		self._list_of_students_data = []
		self._each_student_data = dict()
	
	#Python Function handling the score grading
	def _grading_score(self):
		if self._score >=70 and self._score <= 100:
			return "A"
		elif self._score >=60 and self._score <=69:
			return "B"
		elif self._score >=50 and self._score <=59:
			return "C"
		elif self._score >=40 and self._score <=49:
			return "D"
		elif self._score >=30 and self._score <=39:
			return "E"
		else:
			return "F"
			
	#declaring method for adding each student's data
	def _input(self):
		self._each_student_data["student_name"] = self._std_name
		self._each_student_data["student_score"] = self._score
		self._each_student_data["student_fee_status"] = self._status
		self._each_student_data["student_grade"] = self._grading_score()
		return self._each_student_data
		
	def _add_all_students_data_to_a_file(self):
		if os.path.exists("students_data.json") and os.path.getsize("students_data.json") > 0:
			with open("students_data.json", "r") as f:
				get_students_data = json.load(f)
				get_students_data.append(self._each_student_data)
				with open("students_data.json", "w") as f:
					json.dump(get_students_data, f, indent=4)
				return "New student's data uploaded."
		else:
			with open("students_data.json", "w") as f:
				self._list_of_students_data.append(self._each_student_data)
				json.dump(self._list_of_students_data, f, indent=4)
			return "Flie 'students_data.josn had been created and new student'data uploaded."

# Program testing begins here
while True:
	console.print(f"\n {' '*2}What will you like to do today:{' '*5} \n 1. Enters student's data{' '*5} \n 2. Retrieves student's data\n", style="white on blue bold")
	try:
		get_response_input = int(input("Choose: "))
		if get_response_input == 1:
		#collecting all student data
			console.print(f"\n {' '*6}Welcome To Registration Page \n", style="green bold")
			student_name = input("Input student's full name: ").strip().upper()
				#checking correct score input type
			while True:
				try:
					student_score = int(input("Input student's score: "))
					break
				except:
					console.print("Invalid entry!\nPlease, try again!!!\n\n", style="red on white bold")
					continue
				
				#checking correct fee status input type
			while True:
				student_fee_status = input("Input student's fee status: ").strip().upper()
				if student_fee_status != "PAID" and student_fee_status != "NOT FULLY PAID":
					console.print(" "*9,"Invalid entry!\nEnrtry has to be:\n1. Paid or\n2. Not Fully Paid\nPlease, try again!!!\n\n", style="magenta")
					continue
				else:
					break
					#store each student in a dictionary
			entered_student_data = App(student_name,student_score,student_fee_status)
					
			entered_student_data._input()
					#store each student full data in a list.
			response= entered_student_data._add_all_students_data_to_a_file()
			console.print("\n"+response, style="green bold")
		elif get_response_input == 2:
			console.print(f"\n{' '*5} Welcome To Data Management Portal", style="yellow bold")
			response = input("Do you want to proceed?\n [y/n] : ").strip().lower()
			if response == 'y':
				with open("students_data.json", "r") as f:
					get_all_students_data = json.load(f)
					console.print(f"\n This are all Student's Data Available\n{get_all_students_data}", style="magenta bold")
				count = 0
				total_score = 0
				print(' '*2, "\n S-N | Names", "| Scores", "| Grade", "| Fee Status")
				for x in get_all_students_data:
					console.print(f"\n{' '*3}{count+1}. {' '*2}{x['student_name']}{' '*2} {x['student_score']}{' '*2} {x['student_grade']}{' '*2} {x['student_fee_status']}", style="yellow bold")
					total_score += x["student_score"]
					count+=1
				console.print(f"\n {' '*4}Total Students: {count}\n {' '*4}Class Total Score: {total_score}\n{' '*4} Class Average Score: {total_score/count}", style="magenta bold")
			else:
				console.print("\nProcess aborted!", style="blue on white bold")
				continue
		else:
			pass
	except:
		print("Oops! Wrong input.")
	