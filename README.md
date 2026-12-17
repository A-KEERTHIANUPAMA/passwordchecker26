# PASSWORD STRENGTH CHECKER
A Python program that rates a password as Weak, Medium or Strong and explains how to improve it. 
-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
INGREDIENTS:
1. 10k-most-common.txt : list of 10k most commonly used passwords by SecList
2. getpass: to hide user typing. This keeps the user input out of output and files
3. password_checker.py : The actual program. This will evaluate the password against a set of rules and gives advice. 
-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
WORKING:
The password entered will first be compared against a list of commonly used passwords. If found, it is rated Weak straight away. The program gives advice about it and exits without a score.
If the password is not found in the list, the first stage is done. The program now evaluates the password against a set of rules and with each rule passed, the password is awarded a point (maximum is 6). The rules are as follows:
1. The password must have at least 12 characters
2. The password must have a lowercase letter
3. The password must have an Uppercase letter
4. The password must have a digit
5. The password must have a special character
6. The password must not have a character that is repeated more than 2 times in a row
-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
VERDICT:
1. If the password is a commonly used password, or has less than 8 characters, or has a score of 3 or less, then it is considered 'WEAK'
2. If the password passes all 6 rules, scoring 6/6, it is considered "STRONG"
3. If the password has a score of 4 or 5, it is considered 'AVERAGE'
-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
USE TEST:
------------------------------------
|PASSWORD        | SCORE | RATING  |
|----------------|-------|---------|
|Git123	         | 4/6	 | WEAK    |
|qwerty	         | exit  | WEAK    |
|2628Hello       | 4/6	 | AVERAGE | 
|Wasssuup!!      | 3/6   | WEAK    | 
|Passchecker_26  | 6/6	 | STRONG  |
|HiFriend	     | 3/6   | WEAK    |
------------------------------------
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
<img width="562" height="135" alt="image" src="https://github.com/user-attachments/assets/ef06079c-12b0-410b-b86a-896aadc91a82" />

Test case for a strong password

-------------------------------------------------------------------------------------------------------------------------------------------------------------------

<img width="1077" height="67" alt="image" src="https://github.com/user-attachments/assets/eec9f6a4-245a-4842-b5e6-ba3527e6df3c" />

Test case for a common password

