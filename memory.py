# -*- coding: utf-8 -*-
"""
Artificial Intelligence Lab Skills

Assignment 7 Memory with a twist

Author: Pien Rooijendijk - group 43

Hours spent: 20
"""

import random
import string
import numpy as np
import time

NEW_ROUND = False


class Player:
    """A class used to represent a Player.

    Parameters
    ----------
    playing_number : int
        The number the player will be playing with.

    Methods
    -------
    set_name()
        Sets the name of the player.
    get_name()
        Return the name of the player.
    __str__()
        Return the playing number of the current player.
    __eq__(other)
        Checks if the other Player is equal to the Player.

    """

    def __init__(self, playing_number):
        """Initializing  a Player.

        Parameters
        ----------
        playing_number : int
            The number the player will be playing with.

        """

        self.set_name()
        self.playing_number = playing_number
        self.locations = []
        self.score = 0

    def set_name(self):
        """Sets the name of the player."""

        pass

    def get_name(self):
        """Returns the name of the player.

        Returns
        -------
        str
            The name of the player.

        """

        return self.name

    def __str__(self):
        """Returns the playing number of the current player.

        Returns
        -------
        str
            The playing number of the current player.

        """

        return self.playing_number

    def __eq__(self, other):
        """Checks if the other Player is equal to the Player.

        Parameters
        ----------
        other : Player
            The other Player that is compared.

        Returns
        -------
        bool
            If both self and other have the same variables from
            Player and those variables have the same value.

        """

        # It should not be possible to compare a player object to any other
        # object.
        if not isinstance(other, Player):
            return False
        # Check if the class of the other object is the same as the current
        # player.
        if other.__class__ != self.__class__:
            return False
        # Return if the symbol of the current player is the same as the
        # other player.
        return self.playing_number == other.playing_number


class HumanPlayer(Player):
    """A class used to represent a HumanPlayer, it implements the Player class.

    Parameters
    ----------
    playing_number : int
        The number the player will be playing with.

    Methods
    -------
    set_name()
        Sets the name of the player.
    checked_input_user_column(board)
        Asks the user for input and checks if it is a number and if it is
            in a specific range.
    checked_input_user_row()
        Asks the user for the row and checks if it is a number and if it is
            in a specific range.
    play(board)
        The play method for the human player, it implements the
            checked_input_user_column and checked_input_user_row method for
            checking if the input is valid.

    """

    def __init__(self, playing_number):
        """Initializing  a HumanPlayer.

        Parameters
        ----------
        playing_number : int
            The number the player will be playing with.

        """

        self.playing_number = playing_number
        self.set_name()
        self.locations = []
        self.guessed_letters = []
        self.last_card = ''
        self.list_of_duplicates = []
        self.score = 0

    def set_name(self):
        """Sets the name of the player.

        Returns
        -------
        human_name : str
            The name of the human player.

        """

        question = "Player {} what is your name? "
        human_name = input(question.format(self.playing_number))
        self.name = human_name
        return human_name

    def checked_input_user_column(self, board):
        """Asks the user for the column and checks if it is a number and if
            it is in a specific range.

        Parameters
        ----------
        board : Board
            The board the player is playing on.

        Returns
        -------
        column_user : int
            The checked choice for the column of the user.

        """

        while True:
            # The try-except clause checks if the input from the user is
            # an int or not.
            try:
                question = "{} what will the column of your move be? "
                input_user = input(question.format(self.get_name()))
                column_user = int(input_user)
                # Checking if the input from the user is actually in the range
                # of the board, if not: keep asking.
                if 0 <= column_user < board.width:
                    return column_user
                else:
                    print("The column you want to play is not in the range of",
                          "the board. Please enter a number that is in the",
                          "range of {} upto {}".format(0, board.width - 1))
            except ValueError:
                print("The input you gave is not a number, please enter a",
                      "number for the column.")
                continue

    def checked_input_user_row(self, board):
        """Asks the user for the row and checks if it is a number and if it is
            in a specific range.

        Parameters
        ----------
        board : Board
            The board the player is playing on.

        Returns
        -------
        row_user : int
            The checked choice for the row of the user.

        """

        while True:
            # The try-except clause checks if the input from the user is
            # an int or not.
            try:
                question = "{} what will the row of your move be? "
                input_user = input(question.format(self.get_name()))
                row_user = int(input_user)
                # Checking if the input from the user is actually in the range
                # of the board, if not: keep asking.
                if 0 <= row_user < board.height:
                    return row_user
                else:
                    print("The row you want to play is not in the range of",
                          "the board. Please enter a number that is in the",
                          "range of {} upto {}".format(0, board.height - 1))
            except ValueError:
                print("The input you gave is not a number, please enter a",
                      "number for the column.")
                continue

    def play(self, board):
        """The play method for the human player, it implements the
            checked_input_user_column and checked_input_user_row method for
            checking if the input is valid.

        Parameters
        ----------
        board : Board
            The board the player is playing on.

        Returns
        -------
        int, int
            The coordinates of the card the player wants to turn around.

        """

        return self.checked_input_user_column(board)\
            , self.checked_input_user_row(board)


class RandomComputerPlayer(Player):
    """A class used to represent a RandomComputerPlayer, it implements
        the Player class.

    Parameters
    ----------
    playing_number : int
        The number the player will be playing with.

    Methods
    -------
    set_name()
        Sets the name of the player.
    is_flipped(board, column, row)
        Returns whether the card is not flipped around.
    more_values(, board)
        Checks if there is a match that the computer player has found,
            it saves the moves it has to make to make the match.
    turn_random(self, board)
        Turns a random card around.
    play(board)
        The play method for the computer player. There are three rules
            implemented for the "playing rules" for the computer player.
            To make it easier for the player, the computer can turn around
            cards that are already turned around. But when it sees a match,
            it will turn around those cards and make the match.

    """

    def __init__(self, playing_number):
        """Initializing  a RandomComputerPlayer.

        Parameters
        ----------
        playing_number : int
            The number the player will be playing with.

        """

        self.playing_number = playing_number
        self.set_name()
        self.locations = []
        self.list_of_duplicates = []
        self.last_card = ''
        self.moves = []
        self.score = 0

    def set_name(self):
        """Sets the name of the player.

        Returns
        -------
        human_name : str
            The name of the computer player.

        """

        random_name = "Random AI {}".format(self.playing_number)
        self.name = random_name
        return random_name

    def is_flipped(self, board, column, row):
        """Returns whether the card is not flipped around.

        Parameters
        ----------
        board : Board
            The board the player is playing on.
        column : int
            The column of the card that has to be checked.
        row : int
            The row of the card that has to be checked.

        Returns
        -------
        bool
            Whether the current card is not turned around.

        """

        return board.board_hidden[column][row] == '+'

    def more_values(self, board):
        """Checks if there is a match that the computer player has found,
            it saves the moves it has to make to make the match.

        Parameters
        ----------
        board : Board
            The board the player is playing on.

        Returns
        -------
        bool
            Whether the function has found a list of moves to make to make a
            match for the computer player.

        """

        letter = self.last_card
        # Check if there are more occurences of one letter and return on what
        # indexes of the "location" list they are.
        for number in range(len(board.guessed_letters)):
            if board.guessed_letters.count(letter) >= board.matches:
                for number in range(len(board.guessed_letters)):
                    if letter == board.guessed_letters[number]:
                        self.list_of_duplicates.append(number)
                break
        if len(self.list_of_duplicates) > 0:
            self.moves.clear()
            # Add all moves that correspond to the duplicates to the moves list
            for i in range(len(self.list_of_duplicates)):
                self.moves.append(board.locations[self.list_of_duplicates[i]])
            seen_moves = []
            # Remove the duplicates from the moves list
            for move in self.moves:
                if move in seen_moves:
                    pass
                else:
                    seen_moves.append(move)
            self.moves = seen_moves
            self.list_of_duplicates.clear()
            # Only if the list of moves is equal to the list of matches,
            # then the AI will make the moves.
            return len(self.moves) == board.matches
        else:
            return False

    def turn_random(self, board):
        """Turns a random card around.

        Parameters
        ----------
        board : Board
            The board the player is playing on.

        Returns
        -------
        computer_column : int
            The column the computer player wants to play.
        computer_row : int
            The row the computer player wants to play.

        """

        while True:
            # Get a random row and column with the random package.
            computer_row = random.randint(0, board.height - 1)
            computer_column = random.randint(0, board.width - 1)
            if self.is_flipped(board, computer_column, computer_row):
                return computer_column, computer_row
            else:
                continue

    def play(self, board):
        """The play method for the computer player. There are three rules
            implemented for the "playing rules" for the computer player.
            To make it easier for the player, the computer can turn around
            cards that are already turned around. But when it sees a match,
            it will turn around those cards and make the match.

        Parameters
        ----------
        board : Board
            The board the player is playing on.

        Returns
        -------
        int
            The column the computer player wants to play.
        int
            The row the computer player wants to play.

        """

        move = [0, 0]  # Initialize the next move.
        # The value that decides whether the computer saw a match.
        multiple_values = self.more_values(board)
        # Let the computer sleep for 2 seconds such that the human can
        # comprehend what is happening.
        time.sleep(2)

        # 1) If the agent does not have any information of any card, it selects
        # its first and further cards randomly (If it randomly selects a match
        # it is a coincidence, not a decision by memory).

        # 2) If the agent does not have information about where a match is
        # located, it selects its first card randomly, then checks if it has
        # information where the other matches are located. If it has that
        # information, it will flip its match as its next card, otherwise
        # it will randomly flip the next card.

        # 3) If the agent has information about where a match is located, it
        # automatically flips a match by getting that information from
        # saved information.
        if (multiple_values and len(self.moves) > 0):
            move = self.moves[0]
            del self.moves[0]
            while not self.is_flipped(board, move[0], move[1]):
                move = self.moves[0]
                del self.moves[0]
        else:
            while True:
                move = self.turn_random(board)
                if move not in board.locations:
                    break
                else:
                    continue
        print("{} made the following choice for the column:".format(self.get_name()), move[0])
        print("{} made the following choice for the row:".format(self.get_name()), move[1])
        return move[0], move[1]


class Board():
    """A class used to represent the board.

    Parameters
    ----------
    width : int
        The width of the board.
    height : int
        The height of the board.
    matches : int
        The amount of matches.

    Methods
    -------
    reset_board()
        Resets the board for a new game. It fills the board with random
        letters. When there are more letter than the alphabet, it will
        use capital letters.
    make_hidden_board()
        Makes a hidden board for the new game. It turns every card with a
        letter into a '+'.
    __str__()
        The dunder string method that returns a formatted board with
        the numbers for the columns on top and the playing grid
        underneath it.
    """

    def __init__(self, width, height, matches):
        """Initializing the board.

        Parameters
        ----------
        width : int
            The width of the board.
        height : int
            The height of the board.
        matches : int
            The amount of matches.

        """

        self.width = width
        self.height = height
        self.matches = matches
        self.locations = []
        self.guessed_letters = []
        self.board = self.reset_board()
        try:
            self.board_hidden = self.make_hidden_board()
        except TypeError:
            print("The number of matches is not suitable for the size of",
                  "the board that you chose. Please enter a number of",
                  "matches such that width x height is devisible by the",
                  "number of matches.")
        self.board_letters = self.reset_board()

    def reset_board(self):
        """Resets the board for a new game. It fills the board with random
            letters. When there are more letter than the alphabet, it will
            use capital letters.

        Raises
        ------
        TypeError
            This error will be raised when the number of matches is not
            suitable for the size of the board (width x height is devisible
            by the number of matches).

        Returns
        -------
        list :
            The board filled with letters on random places.

        """

        if ((self.width * self.height) % self.matches == 0):
            # Calculate how many different tiles are needed.
            letters_needed = int((self.width * self.height) / self.matches)
            alphabet_lower_case = list(string.ascii_lowercase)
            random.shuffle(alphabet_lower_case)
            # When the letters is needed is above 26, the capital letters
            # will also be used.
            if letters_needed > 26:
                alphabet_upper_case = list(string.ascii_uppercase)
                random.shuffle(alphabet_upper_case)
                cards = alphabet_lower_case + alphabet_upper_case
                # Create an amount of cards with the same letter according
                # to the amount of matches.
                cards = cards[:letters_needed] * self.matches
                random.shuffle(cards)
            else:
                # Only the "normal" letters will be used.
                cards = alphabet_lower_case[:letters_needed] * self.matches
                random.shuffle(cards)
            board = np.empty((self.width, self.height), dtype=object)
            for x in range(self.width):
                for y in range(self.height):
                    # Take the first card from the pile.
                    board[x][y] = cards[0]
                    # Delete the first card from the pile and move on.
                    del cards[0]
            return board
        else:
            raise TypeError

    def make_hidden_board(self):
        """Makes a hidden board for the new game. It turns every card with a
            letter into a '+'.

        Raises
        ------
        TypeError
            This error will be raised when the number of matches is not
            suitable for the size of the board (width x height is devisible
            by the number of matches)..

        Returns
        -------
        board : list
            The board "hidden" with '+' for every card.

        """

        try:
            if ((self.width * self.height) % self.matches == 0):
                # Calculate how many different tiles are needed.
                letters_needed = int((self.width * self.height) / self.matches)
                x_string = "+ " * letters_needed * self.matches
                x_list = list(x_string.split(" "))
                board = np.empty((self.width, self.height), dtype=object)
                for x in range(self.width):
                    for y in range(self.height):
                        # Take the first card from the pile.
                        board[x][y] = x_list[0]
                        # Delete the first card from the pile and move on.
                        del x_list[0]
                return board
            else:
                raise TypeError
        except IndexError:
            print("Warning: you chose a board with a width and height that",
                  "are too large, please choose a lower width and",
                  "height for the board.")

    def __str__(self):
        """The dunder string method that returns a formatted board with
            the numbers for the columns on top and the playing grid
            underneath it.

        Returns
        -------
        str
            The formatted board.

        """

        startEnd = ' ---'
        board_col_numbers = '   '.join(map(str, range(self.width)))
        board_bottom = ""
        for y in range(self.height):
            board_bottom += str(y) + ' '  # The row numbers
            for x in range(self.width):
                board_bottom += '| ' + str(self.board_hidden[x][y]) + ' '
            board_bottom += '| \n  ' + startEnd * self.width + '\n'
        return "    {}\n  {}\n{}".format(board_col_numbers,
                                         startEnd * self.width, board_bottom)


class Memory:
    """A class used to represent the memory game.


    Methods
    -------
    set_measurements()
        Asks the user for the width and height and checks if it are a numbers
        and if it is in a specific range.
    set_matches()
        Asks the user for the matches and checks if it is a number and if
        it valid for the board.
    is_match(guessed_cards)
        Returns if there is a match in the guessed cards list.
    all_cards_turned()
        Checks if all cards are turned (then it is game over).
    remove_letters(player)
        When a match is made, the guessed letter is removed from the
        guessed_letters list.
    play(player)
        The play method for the memory game, it is the main loop of the
        program.

    """

    def __init__(self):
        """Initializing the memory game."""

        self.set_measurements()
        self.set_matches()
        self.board = Board(self.width, self.height, self.matches)
        self.board_hidden = self.board.board_hidden
        self.board_letters = self.board.board_letters

    def set_measurements(self):
        """Asks the user for the width and checks if it is a number and if
            it is in a specific range.

        Returns
        -------
        int
            The checked choice for the width of the user.

        """

        while True:
            try:
                width_user = input("What will the width be of the board? ")
                self.width = int(width_user)
                int(width_user)
            except ValueError:
                print("{} is not a number, please enter a number for the width.".format(width_user))
                continue
            try:
                height_user = input("What will the height be of the board? ")
                self.height = int(height_user)
                int(height_user)
                break
            except ValueError:
                print("{} is not a number, please enter a number for the height.".format(height_user))
                continue

    def set_matches(self):
        """Asks the user for the matches and checks if it is a number and if
            it valid for the board.

        Returns
        -------
        int
            The checked choice for the matches of the user.

        """

        while True:
            try:
                matches_user = input("What will the number of matches be? ")
                self.matches = int(matches_user)
                if (self.width * self.height) / self.matches <= 52:
                    if ((self.width * self.height) % int(matches_user) == 0):
                        return int(matches_user)
                    else:
                        print("The number of matches is not suitable for the",
                              "size of the board that you chose. Please enter",
                              "a number ofmatches such that width x height is",
                              "devisible by the number of matches.")
                        continue
                else:
                    print("The board you want to specify with the given width",
                          "and height is too much to make matches with.",
                          "Please choose a lower height and width.")
                    self.set_measurements()
                    continue
            except ValueError:
                print("The input you gave is not a number, please enter a",
                      " number for the column.")
                continue

    def is_match(self, guessed_cards):
        """Returns if there is a match in the guessed cards list.

        Parameters
        ----------
        guessed_cards : list
            The list filled with guessed cards so far.

        Returns
        -------
        result : bool
            Whether there is a match found.

        """

        result = False
        if (len(guessed_cards) > 0):
            result = all(elem == guessed_cards[0] for elem in guessed_cards)
        return result

    def all_cards_turned(self):
        """Checks if all cards are turned (then it is game over).

        Returns
        -------
        bool
            Whether all cards are turned around.

        """

        return (self.board_hidden == self.board_letters).all()

    def remove_letters(self, player):
        """When a match is made, the guessed letter is removed from the
            guessed_letters list.

        Parameters
        ----------
        player : Player
            The current player.

        """

        indexes = []
        # Get the indexes on which the guessed letter is saved.
        for i in range(len(self.board.guessed_letters)):
            if self.board.guessed_letters[i] == player.last_card:
                indexes.append(i)
        # Remove the location from the locations list.
        for index in sorted(indexes, reverse=True):
            del self.board.locations[index]
        # Remove the letter from the guessed_letters list
        self.board.guessed_letters = [i for i in self.board.guessed_letters \
                                      if i != player.last_card]

    def play(self, player):
        """The play method for the memory game, it is the main loop of the
            program.

        Parameters
        ----------
        player : Player
            The current player.

        Returns
        -------
        bool
            Whether the current player is still playing.

        """

        guesses = 0
        guessed_cards = [None] * self.matches
        index = 0
        playing = True
        # Print the board before the first move of the current player.
        print(self.board.__str__())
        # The current player can play until it is the turn of the other player.
        while (guesses < self.matches and playing):
            while True:
                # Use the checked input from the user to transform the hidden
                # cards to cards with letter on it. Also check if the card the
                # current player wants to turn around is not already turned
                # around.
                print("---------------------------------------")
                checked_inputs_player = player.play(self.board)
                column_user = checked_inputs_player[0]
                row_user = checked_inputs_player[1]
                if self.board_hidden[column_user][row_user] != \
                        self.board_letters[column_user][row_user]:
                    self.board_hidden[column_user][row_user] = \
                        self.board_letters[column_user][row_user]
                    break
                else:
                    print("This card already turned around, please turn",
                          "around another card.")

            # Append the guessed indexes to the guessed index of the current
            # player so far, also to the board.
            self.board.locations.append([column_user, row_user])

            self.board.guessed_letters.append(self.board_hidden[column_user][row_user])

            # Gets the last played card of the current player.
            player.last_card = self.board_hidden[column_user][row_user]
            # Append the guessed letters to the array.
            guessed_cards[index] = self.board_hidden[column_user][row_user]

            # Print the board after one guess.
            print(self.board.__str__())
            guesses += 1
            index += 1
            # Checks if the current player is the winner.
            if self.is_match(guessed_cards) and \
                    guessed_cards[self.matches - 1] is not None:
                if (self.all_cards_turned()):
                    player.score += 1
                    return False
                else:
                    # The current player can pick new cards after getting
                    # a match.
                    message = "You have made a match! You can draw {} cards again."
                    player.score += 1
                    print(message.format(self.matches))
                    guesses -= self.matches
                    guessed_cards = [None] * self.matches
                    index = 0
                    self.remove_letters(player)
                    player.list_of_duplicates.clear()

            # Display the board for the next player because the current player
            # has lost its turn.
            elif (guessed_cards[self.matches - 1] is not None):
                # Turn the cards around again for the next player
                last_guesses = self.board.locations[self.matches * -1:]
                for number in range(len(last_guesses)):
                    # [number][0] = column and [number][1] = row
                    self.board_hidden[last_guesses[number][0]][last_guesses[number][1]] = '+'
                print("{} has not made a match. It is the turn of the other player.".format(player.get_name()))
                print("---------------------------------------")
                playing = False
                return True


def welcome_messages():
    """Prints the welcome messages."""

    print("Welcome to Memory: memory puzzle with a twist!")
    print("The twist in this game of memory will be that YOU can choose",
          "the number of matches that is going to be made. Furthermore,",
          "YOU can also chose the width and height of the board.")


def print_options():
    """Prints the options for the amount of players for the user.

    Returns
    -------
    choice_player : str
        The choice of the user.

    """

    option_one = "Do you want to play on your own? (1) \n"
    option_two = "Do you want to play with two human players? (2) \n"
    option_three = "Do you want to play against a computer player? (3) \n"
    option_four = \
        "Or do you want to see how two computers play against each other? (4)"
    option = "\nChoose your option according to the numbers: "
    option_message = option_one + option_two + option_three + option_four \
        + option
    choice_player = input(option_message)
    return choice_player


def single_player(game, player_one):
    """For if the game only has one player.

    Parameters
    ----------
    game : Memory
        The memory game.
    player_one : Player
        The single player.

    Returns
    -------
    bool
        If the game is still playing.

    """

    # Only make a new game when the global boolean is true, otherwise the
    # current game is still running.
    global NEW_ROUND
    if NEW_ROUND:
        NEW_ROUND = False
        game = Memory()

    while True:
        if not game.play(player_one):
            print("You made the right matches!")
            question = "Do you want to play another game? [y/n] "
            choice_player_again = input(question).lower()
            # Asking for a new game:
            if choice_player_again == "n":
                print("Thanks for playing. Goodbye!")
                return False
            elif choice_player_again != "y":
                print("Sorry, you did not answer with y or n, the game will",
                      "quit. Goodbye!")
                return False
            else:
                print("New game is started...")
                print("---------------------------------------")
                # Set the score to zero, since there will not be made another
                # player (playing with the same player)
                player_one.score = 0
                NEW_ROUND = True
                return True
        return True


def multi_player(game, player_one, player_two):
    """For if the game only has two players.

    Parameters
    ----------
    game : Memory
        The memory game.
    player_one : Player
        The first player.
    player_two : Player
        The second player.

    Returns
    -------
    bool
        If the game is still playing.

    """

    # Only make a new game when the global boolean is true, otherwise the
    # current game is still running.
    global NEW_ROUND
    if NEW_ROUND:
        NEW_ROUND = False
        game = Memory()

    while True:
        if not game.play(player_one) or not game.play(player_two):
            if player_one.score > player_two.score:
                winner = player_one
            else:
                winner = player_two
            score = max(player_one.score, player_two.score)
            message = "Player {}, {} is the winner with {} points!"
            print(message.format(winner.playing_number, winner.get_name(), score))
            # Asking for a new game:
            question = "Do you want to play another game? [y/n] "
            choice_player_again = input(question).lower()
            if choice_player_again == "n":
                print("Thanks for playing. Goodbye!")
                return False
            elif choice_player_again != "y":
                print("Sorry, you did not answer with y or n, the game will",
                      "quit. Goodbye!")
                return False
            else:
                print("New game is started...")
                print("---------------------------------------")
                # Set the score to zero, since there will not be made another
                # player (playing with the same player)

                player_one.score = 0
                player_two.score = 0
                NEW_ROUND = True
                return True


def make_players():
    """Making the players according to the choice of the user.

    Returns
    -------
    player_one : Player
        The first player.
    player_two : Player
        The second player.
    bool
        Whether it has only one player.

    """

    # Make players according to the choice of the user.
    asking = True
    while asking:
        choice_player = print_options()
        if choice_player == "1":
            player_one = HumanPlayer(1)
            player_two = None
            one_player = True
            asking = False
            return player_one, player_two, one_player
        elif choice_player == "2":
            player_one = HumanPlayer(1)
            player_two = HumanPlayer(2)
            asking = False
            return player_one, player_two, False
        elif choice_player == "3":
            player_one = HumanPlayer(1)
            player_two = RandomComputerPlayer(2)
            asking = False
            return player_one, player_two, False
        elif choice_player == "4":
            player_one = RandomComputerPlayer(1)
            player_two = RandomComputerPlayer(2)
            asking = False
            return player_one, player_two, False
        else:
            print("{} is not one of the options. Please enter a valid number.".format(choice_player))
            continue
        break


# The main loop
if __name__ == "__main__":
    welcome_messages()
    # Make a new game
    players = make_players()
    player_one = players[0]
    player_two = players[1]
    one_player = players[2]
    game = Memory()
    if one_player:
        while single_player(game, player_one):
            pass
    else:
        while multi_player(game, player_one, player_two):
            pass
