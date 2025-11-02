# LeetCode Question 9
# Program to find palindrome numbers

class Solution:
    def isPalindrome(self, x: int) -> bool:
        # Negative numbers are not palindromes
        if x < 0:
            return False
        
        # Convert the number to string
        s = str(x)
        
        # Check if the string is the same forwards and backwards
        return s == s[::-1]