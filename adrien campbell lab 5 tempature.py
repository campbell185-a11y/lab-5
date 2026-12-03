#Adrien Campbell Python. Write a Fahrenheit to Celsius conversion table from -300 to 212 to a file

#write a function that creates the table and writes it to tempConv.txt
def writeTempTable():
    #this opens tempConv.txt so it can be written to
    with open("tempConv.txt", "w") as outFile:
        #writes the two column headers with 10 spaces each
        outFile.write("{0:>10}{1:>10}\n".format("Fahrenheit", "Celsius"))

        #starts at -300 degrees Fahrenheit for the while loop
        fahr = -300
        #keeps looping until Fahrenheit goes past 212
        while fahr <= 212:
            #converts Fahrenheit to Celsius
            celsius = (fahr - 32) * 5.0 / 9.0
            #writes both numbers as 10 characters wide with 3 decimal places
            outFile.write("{0:10.3f}{1:10.3f}\n".format(fahr, celsius))
            #adds 1 to fahr so the loop moves to the next temperature
            fahr = fahr + 1

#main function to run the program
def main():
    writeTempTable()

#executes the command
main()