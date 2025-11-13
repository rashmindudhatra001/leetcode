# Given a valid (IPv4) IP address, return a defanged version of that IP address.

# A defanged IP address replaces every period "." with "[.]".


class Solution:
    def defangIPaddr(self, address):
        result = ""
        for ch in address:
            if ch == ".":
                result += "[.]"
            else:
                result += ch
        return result


class Solution1:
    def defangIPaddr(self, address):
        return address.replace(".", "[.]")




obj = Solution()
print(obj.defangIPaddr("1.1.1.1"))         # Output: "1[.]1[.]1[.]1"
print(obj.defangIPaddr("255.100.50.0"))    # Output: "255[.]100[.]50[.]0"

obj = Solution1()
print(obj.defangIPaddr("1.1.1.1"))         # Output: "1[.]1[.]1[.]1"
print(obj.defangIPaddr("255.100.50.0"))    # Output: "255[.]100[.]50[.]0"



        