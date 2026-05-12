def calculate_grade(score):
    while True:
        try:
        	if score >= 50 and score  <= 100:
        		return "Pass"
        	elif score >= 0 and score <50:
        		return "Fail"
        except ValueError :
        	print("Invalid ,try entering a correct score")
    		