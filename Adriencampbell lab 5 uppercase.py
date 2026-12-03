#Adrien Campbell Python. Read regular.txt and write all characters in uppercase to uppercase.txt

#write a function that reads the file line by line and writes uppercase text to a new file
def convertToUppercase():
    #opens regular.txt for reading
    with open("regular.txt", "r") as inFile:
        #opens uppercase.txt for writing
        with open("uppercase.txt", "w") as outFile:
            #reads the first line before starting the while loop
            aLine = inFile.readline()
            #keeps going until readline returns an empty string at the end of the file
            while aLine != "":
                #converts the line to uppercase and writes it to the output file
                outFile.write(aLine.upper())
                #reads the next line so the loop keeps moving
                aLine = inFile.readline()

#main function to run the program
def main():
    convertToUppercase()

#executes the command
main()