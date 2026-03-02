class Menu:
## Constructs a menu with no options.
#
    def __init__(self):
        self._options = []
## Adds an option to the end of menu.
# @param option the option to add
#
    def addOption(self, option):
        self._options.append(option)
    ## Displays the menu, with options numbered starting with 1, and prompts
    # the user for input. Repeats until a valid input is supplied.
    # @return the number that the user supplied
#
    def getInput(self):
        done = False
        while not done:
            print('-' * 80, '\n')
            for i in range(len(self._options)):
                print("%d. %s" % (i + 1, self._options[i]))

            try:
                userChoice = int(input("\nEnter choice (1-3): "))
                if userChoice < 1 or userChoice > len(self._options):
                    print("Enter a 1-3 only\n")
                else:
                    done = True
            except ValueError:
                print("Invalid input. Enter a number only.\n")

        return userChoice
    

def main():
    mainMenu = Menu()

    def buildOptions():
        mainMenu.addOption("Python coding questions")
        mainMenu.addOption("Python trivia quastions")
        mainMenu.addOption("Exit program")

    buildOptions()
    choice = mainMenu.getInput()
if __name__ == '__main__':
    main()