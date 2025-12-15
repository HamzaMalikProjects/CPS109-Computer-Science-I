#CCPS109 Labs Hamza Malik 501112545 
# SUCCESSFUL
#Problem1 - Ascending list
def is_ascending(items):
    # Loop from the second item to the end
    for i in range(1, len(items)):
       # Check if the previous item is greater than or equal to the current
        if items[i-1] >= items[i]:
            # Not ascending
            return False    
    # If the loop finishes, it's ascending
    return True    

# SUCCESSFUL
#Problem2 - Bishops on a binge 
def safe_squares_bishops(n, bishops):
    cell = 0  # Safe square counter
    # Loop through each row
    for row in range(n):
        # Loop through each column
        for coloumn in range(n):
            safe = True  # Assume this square is safe
            # Check this square against every bishop
            for position in bishops:
                # Check if the square is on a diagonal attack path
                if abs(row - position[0]) == abs(coloumn - position[1]):
                    safe = False  # Square is attacked
                    break  # No need to check other bishops
            # If safe after checking all bishops
            if safe:
                cell += 1  # Increment safe count
    return cell  # Return total count

# SUCCESSFUL
#Problem3 - Even The Odds
def only_odd_digits(n):
    # Convert the number n into a list of its digits
    digits = [int(x) for x in str(n)] 
    # Loop through each digit in the list
    for num in digits:
        # Check if the digit is even
        if num % 2 == 0:
            # If an even digit is found, return False
            return False
    # If the loop finishes, all digits were odd, so return True
    return True

# SUCCESSFUL
#Problem4 - Collecting numbers
def collect_numbers(perm):
    #Calculates rounds to collect numbers
    n = len(perm)
    # Create inverse map: inv[number] = position
    inv = [0] * n
    for j in range(n):
        number = perm[j]
        inv[number] = j 
    # Calculate rounds
    rounds = 1  # Start with one round
    # Check if a number appears before the previous one
    for i in range(1, n):
        # If position of 'i' < position of 'i-1', need new round
        if inv[i] < inv[i-1]:
            rounds += 1     
    return rounds

# SUCCESSFUL
#Problem5 - Cyclops numbers
def is_cyclops(n):
    # Cyclops: odd digits, middle digit 0. 
    flag = 0  # 1 if middle is 0
    x = 0     # Digit position (from right)
    if n < 0:  # No negatives
        return False
    # Get digit count
    digits_len = len(str(n))
    # Must be odd length
    if digits_len % 2 == 0:
        return False
    # Middle index
    mid = int(digits_len/2)
    # Special case for 0
    if digits_len == 1 and n == 0:
        return True
    # Check digits right-to-left
    while n > 0:
        # 0 found, but not in middle
        if n % 10 == 0 and x != mid:
            return False
        # 0 found in middle
        elif n % 10 == 0 and x == mid:
            flag = 1  # Set flag
        # Chop last digit
        n //= 10
        # Move to next position
        x += 1
    # True if middle was 0 (flag is 1)
    if flag == 1:
        return True
    else:
        return False

  # SUCCESSFUL
#Problem6 - Collapse positive integer intervals
def collapse_intervals(items):
    result, index = '', 0  # 'result' stores the output string, 'index' is our main pointer
    # Loop through the 'items' list
    while index < len(items):
        initial = index  # 'initial' marks the start of a potential range
        # Always add the number at the start of the range
        result += str(items[initial])
        # Check if the next numbers are consecutive
        while initial + 1 < len(items) and items[initial] + 1 == items[initial + 1]: 
            initial += 1  # Extend the range
        # If 'initial' moved, we found a range (e.g., 1-3)
        if initial != index:
            index = initial + 1  # Move main 'index' past this range
            # Add the end of the range
            result += '-' + str(items[initial])
        else:
            # No range found, just a single number
            index += 1  # Move to the next item
        # If this isn't the last item/range, add a comma
        if index != len(items):
            result += ','
    return result  # Return the collapsed string

# SUCCESSFUL
#Problem7 - Count Dominators
def count_dominators(items):
    length = len(items)  # Get list length
    start = 1    # Count starts at 1 (last item is always a dominator)
    if (length == 0):    # Handle empty list
        return 0
    last_element = items[-1]  # Current max, starting from the right
    # Loop from right-to-left
    for e in reversed (items):
        # If this item is larger than the max seen so far
        if last_element < e:
            start = start + 1  # It's a new dominator
            last_element = e   # Update the max
    return start  # Return total count

# SUCCESSFUL
#Problem8 - Like a kid in a candy store, except without money
def candy_share(candies):
   # Simulates candy sharing game, returns rounds to stable state.
    current_candies = list(candies)
    n = len(current_candies)
    rounds = 0
    # Loop while any child has > 1 candy
    while any(c > 1 for c in current_candies):
        # Holds counts for the next round (simultaneous moves)
        next_candies = [0] * n
        for i in range(n):
            if current_candies[i] >= 2:
                # Child keeps remainder
                next_candies[i] += current_candies[i] - 2
                # Pass one left (wrap)
                next_candies[(i - 1) % n] += 1
                # Pass one right (wrap)
                next_candies[(i + 1) % n] += 1
            else:
                # Child keeps their 0 or 1 candy
                next_candies[i] += current_candies[i]
        current_candies = next_candies
        rounds += 1
    # Stable state reached
    return rounds

# SUCCESSFUL
#Problem9 - Beat The Previou
def extract_increasing(digits):
    result = []
    # 'previous' tracks the last number added
    # 'current' builds the next potential number
    current, previous = 0, -1
    for i in range(len(digits)):
        d = int(digits[i])
        # Add the digit to the number we are currently building
        current = (current * 10) + d     
        # If the number we've built is larger than the previous one...
        if current > previous:
            result.append(current)
            previous = current
            current = 0
    return result

# SUCCESSFUL
#Problem10 - Taxi Zum Zum
def taxi_zum_zum(moves):
    # Represents 4 directions [dx, dy]:
    # 0: North, 1: East, 2: South, 3: West
    xy_coordinate = [[0, 1], [1, 0], [0, -1] ,[-1, 0]]
    # x,y is the position. current_origin is the direction index (0-3).
    x, y, current_origin = 0, 0, 0
    for i in moves:
        if i =='R':   # Turn right
            current_origin = (current_origin + 1) % 4
        elif i =='L':   # Turn left
            current_origin = (current_origin - 1) % 4
        else:   # Move forward ('F')
            # Add the [dx, dy] from the current direction
            x = x + xy_coordinate[current_origin][0]
            y = y + xy_coordinate[current_origin][1]
    return (x,y)   # Return the final (x, y) position

# SUCCESSFUL
#Problem11 - Interesting, intersecting
def squares_intersect(s1,s2):
    # s1 and s2 are (x, y, length)
    # Get bottom-left (x1, y1) for square 1
    square1_x1, square1_y1 = s1[0], s1[1]
    # Calculate top-right (x2, y2) for square 1
    square1_x2 = square1_x1 + s1[2]   
    square1_y2 = square1_y1 + s1[2]   
    # Get bottom-left (x1, y1) for square 2
    square2_x1, square2_y1 = s2[0], s2[1]
    # Calculate top-right (x2, y2) for square 2
    square2_x2 = square2_x1 + s2[2]
    square2_y2 = square2_y1 + s2[2]
    # Check for horizontal separation (no X-axis overlap)
    if (square1_x2 < square2_x1) or (square2_x2 < square1_x1):
        return False  # Do not intersect
    # Check for vertical separation (no Y-axis overlap)
    if (square1_y2 < square2_y1) or (square2_y2 < square1_y1):
        return False  # Do not intersect
    # If no separation on either axis, they must intersect
    return True

# SUCCESSFUL
#Problem12 - Bulgarian solitaire
def bulgarian_solitaire(piles, k):
    #Counts the number of moves to reach the steady state of [1, 2, ..., k].
    # The target state is a set of numbers from 1 to k
    target_state = set(range(1, k + 1))
    current_piles = list(piles)
    rounds = 0
    # Loop until the current set of piles matches the target
    while set(current_piles) != target_state:
        # New pile's size is the number of current piles
        num_piles = len(current_piles)
        # Create next state: decrement all by 1, remove 0s
        current_piles = [p - 1 for p in current_piles if p > 1]
        # Add the new pile
        current_piles.append(num_piles)
        rounds += 1
    return rounds

# SUCCESSFUL
#Problem13 - Nearest smaller element
def nearest_smaller(items):
    """
    For each item, find the nearest smaller element
    from the original list.
    """
    result = []
    n = len(items)
    # Loop for each element 'i'
    for i in range(n):
        current_val = items[i]
        # Default replacement is the item itself
        best_replacement = current_val
        min_distance = float('inf')
        # Loop 'j' checks every *other* element as a replacement
        for j in range(n):
            if i == j:
                continue
            other_val = items[j]
            # Rule 1: Check if 'j' is smaller
            if other_val < current_val:
                distance = abs(i - j)
                # Rule 2: Check if it's the *nearest* so far
                if distance < min_distance:
                    min_distance = distance
                    best_replacement = other_val
                # Rule 3: Tie-breaker for equal distance
                elif distance == min_distance:
                    # Pick the smaller value
                    best_replacement = min(best_replacement, other_val)
        result.append(best_replacement)
    return result

# SUCCESSFUL
#Problem14 - Fulcrum
def can_balance(items):
    negative = -1  # Return this if no balance point
    # Try every index 'num' as the fulcrum
    for num in range(len(items)):
        L_torque, R_torque = 0, 0
        # Calculate torque for the LEFT side
        for num1 in range(0, num):
            L_torque = L_torque + items[num1] * (num - num1)
        # Calculate torque for the RIGHT side
        for num2 in range(num + 1, len(items)):
            R_torque = R_torque + items[num2] * (num2 - num)
        # Check for balance
        if(R_torque == L_torque):
            return num  # Found a balance point, return its index
    return negative  # No balance point was found

# SUCCESSFUL
#Problem15 - Ryerson Letter Grade
def ryerson_letter_grade(n):
    if n < 50: # Handle F grade
        return 'F'
    # Handle A grades (A+, A, A-)
    elif n > 89:
        return 'A+'
    elif n > 84:
        return 'A'
    elif n > 79:
        return 'A-'
    tens = n // 10 # Get the tens digit (e.g., 78 -> 7)
    ones = n % 10 # Get the ones digit (e.g., 78 -> 8)
    # Determine the modifier (+, -, or empty)
    if ones < 3:
        adjust = "-"
    elif ones > 6:
        adjust = "+"
    else:
        adjust = ""
    # Map 5, 6, 7 (tens) to D, C, B
    return "DCB"[tens - 5] + adjust

# SUCCESSFUL
#Problem16 - All Your Bases Are Belong To Us
def group_and_skip(n, out, ins):
    result = [] # Stores the output digits
    while n != 0: # Loop until n is zero
        result.append(n % out) # Get remainder (the 'digit')
        n //= out # Divide by 'out' base
        n *= ins # Multiply by 'in' base
    return result

# SUCCESSFUL
#Problem17 - Count Troikanoff, I presume
import collections
def count_troikas(items):
    """
    Counts "troikas" (i, j, k) where i<j<k,
    items[i]==items[j]==items[k], and j-i == k-j.
    """
    # Map values to a list of their indices
    pos_map = collections.defaultdict(list)
    for i, item in enumerate(items):
        pos_map[item].append(i)
    troika_count = 0
    # Check each list of indices for troikas
    for positions in pos_map.values():
        # Must have at least 3 indices to form a troika
        if len(positions) < 3:
            continue
        # Use a set for fast O(1) lookups
        pos_set = set(positions)
        # Check all pairs (i, j) to find a third (k)
        for a in range(len(positions)):
            for b in range(a + 1, len(positions)):
                i = positions[a]
                j = positions[b]
                # 'k' must be at the same distance
                stride = j - i
                k = j + stride
                # Check if this calculated 'k' exists
                if k in pos_set:
                    troika_count += 1
    return troika_count

# SUCCESSFUL
#Problem18 - Sum Of two squares
def sum_of_two_squares(n):
    root = int(n**0.5) # Start checking from the integer root of n
    # Iterate from the root down to 1
    for i in range(root, 0, -1):
        diff = n - (i*i) # Calculate the remaining value
        # Get the integer root of the remainder
        diff_int = int(diff**0.5)
        # Check if the remainder is a perfect square
        if diff_int ** 2 == diff and diff_int > 0:
            return i, diff_int # Found two squares

# SUCCESSFUL
#Problem19 -  Bridge hand shorthand form
def bridge_hand_shorthand(hand):
    """Converts a bridge hand into abbreviated shorthand."""
    # Translate card names to 'A', 'K', 'Q', 'J', or 'x'
    rank_map = {
        'ace': 'A', 'king': 'K', 'queen': 'Q', 'jack': 'J',
        'ten': 'x', 'nine': 'x', 'eight': 'x', 'seven': 'x',
        'six': 'x', 'five': 'x', 'four': 'x', 'three': 'x', 'two': 'x'
    }
    # Define sorting order: AKQJ first
    rank_sort_key = {'A': 1, 'K': 2, 'Q': 3, 'J': 4, 'x': 5}
    # Create empty lists for each suit
    suits_map = {
        'spades': [],
        'hearts': [],
        'diamonds': [],
        'clubs': []
    }
    # Populate the suit lists with shorthand ranks
    for rank, suit in hand:
        shorthand_rank = rank_map.get(rank, 'x')
        suits_map[suit].append(shorthand_rank)
    shorthand_parts = [] # Final list of suit strings
    # Iterate through suits in standard order
    for suit in ['spades', 'hearts', 'diamonds', 'clubs']:
        ranks_in_suit = suits_map[suit]
        if not ranks_in_suit:
            # Use '-' for an empty suit
            shorthand_parts.append('-')
        else:
            # Sort ranks (e.g., A, K, x, x)
            sorted_ranks = sorted(
                ranks_in_suit,
                key=lambda r: rank_sort_key[r]
            )
            shorthand_parts.append("".join(sorted_ranks))
    # Combine all suit strings with spaces
    return " ".join(shorthand_parts)

# SUCCESSFUL
#Problem20 - Count growlers
def count_growlers(animals):
    store = 0  # Final growling count
    # Check each animal
    for i, value in enumerate(animals):
        temp = 0  # Net 'dog'/'god' count
        # 'cat' or 'dog' looks left
        if(value == 'cat' or value == 'dog'):
            # Iterate leftwards
            for k in range(i):
                # Check item to the left
                if(animals[(i - k) - 1] == 'dog' or animals[(i - k) - 1] == 'god'):
                    temp += 1
                else:
                    temp -= 1
        # 'tac' or 'god' looks right
        elif(value == 'tac' or value == 'god'):
            # Iterate rightwards
            for k in range(len(animals) - i-1):
                # Check item to the right
                if(animals[(i + k) + 1] == 'dog' or animals[(i + k) + 1] == 'god'):
                    temp += 1
                else:
                    temp -= 1
        # If the net count is positive, it's a growler
        if(temp > 0):
            i += 1
            store += 1  # Increment growler count
    return store

# SUCCESSFUL
#Problem21 - Carry on Pythonista
def count_carries(a, b):
    # Ensure x is smaller, y is larger
    x, y = min(a, b), max(a, b)
    count, carry = 0, 0
    # Loop while x has digits or a carry exists
    while x != 0 or carry != 0:
        last_x = x % 10  # Get last digit
        last_y = y % 10
        total = last_x + last_y + carry  # Sum digits
        if total > 9:  # Check if this sum causes a carry
            count += 1
            carry = total // 10  # Calculate new carry
        else:
            carry = 0  # No carry
        # Move to the next digits
        x, y = x // 10, y // 10
    return count

# SUCCESSFUL
#Problem22 - Expand positive integer intervals
def expand_intervals(intervals):
    result = []
    if not intervals:  # Handle empty string
        return result
    # Split string by comma (e.g., "1-3", "5")
    string = intervals.split(',')
    # Process each part
    for element in string:
        # Split by dash (e.g., "1-3" -> ["1", "3"])
        Range = element.split('-')
        i = int(Range[0])  # Get start number
        if len(Range) == 1:  # It's a single number
            result.append(i)
        else:  # It's a range
            # Loop from start to end (inclusive)
            while i <= int(Range[1]):
                result.append(i)
                i += 1
    return result

# SUCCESSFUL
#Problem23 - Sevens rule, zeros drool
def seven_zero(n):
    current, answer = 1, 0  # current = number of digits
    seven, zero = str(7), str(0)
    while True:
        # If n is div by 2 or 5, we must use zeros
        if n % 2 == 0 or n % 5 == 0:
            x = 1
            # Check combos of 7s and 0s (e.g., 700, 770, 777)
            while x <= current:
                value = int(x * seven + (current-x) * zero)
                if value % n == 0:
                    answer = value
                    break  # Found it
                x += 1
        else:
            # n not div by 2 or 5, check only 7s (e.g., 7, 77, 777)
            value = int(current * seven)
            answer = value if value % n == 0 else 0
        current += 1  # Increase number of digits
        if answer > 0:
            return answer  # Return if found
            break

# SUCCESSFUL
#Problem24 - What do you hear, what do you say?
def count_and_say(digits):
    # digit_holder stores unique digits, count_digit stores counts
    digit_holder, count_digit, prev = [], [], ''
    i = -1  # Index for count_digit
    if len(digits) == 0:
        return " "  # Handle empty input
    for element in digits:
        if element == prev:
            # Same digit, increment its counter
            count_digit[i] += 1
        else:
            # New digit
            digit_holder.append(element)  # Store new digit
            i += 1
            count_digit.append(1)  # Start count at 1
            prev = element  # Set new previous digit
    result = ""
    i = 0
    # Build result string (e.g., count + digit -> "3" + "1")
    for element in digit_holder:
        result += str(count_digit[i]) + element
        i += 1
    return result

# SUCCESSFUL
#Problem25 - Rational lines of action
from fractions import Fraction
def calkin_wilf(n):
    result = []  # Use as a queue (BFS)
    frac = Fraction(1,1)
    result.append(frac)  # Add the root node (1/1)
    # Loop to find the Nth element (1-indexed)
    while n > 0:
        remove = result.pop(0)  # Get next parent
        frac = remove  # Store this as the potential Nth element
        numerator = remove.numerator
        denominator = remove.denominator
        # Generate left child: a / (a+b)
        frac1 = Fraction(numerator, (numerator + denominator))
        # Generate right child: (a+b) / b
        frac2 = Fraction((numerator + denominator), denominator)
        # Add children to the queue
        result.append(frac1)
        result.append(frac2)
        n -= 1  # Decrement N
    return frac  # Returns the Nth element

# SUCCESSFUL
#Problem26 - Riffle Shuffle Kerfuffle
def riffle(items, out=True):
    result = []
    if items == []:
        return []
    half = len(items) // 2  # Find the midpoint
    if out == True:
        # Out-shuffle: First half top, Second half bottom
        first_half = items[:half]
        second_half = items[half:]
    elif out != True:
        # In-shuffle: Second half top, First half bottom
        first_half = items[half:]
        second_half = items[:half]
    # Interleave the two halves
    for i in range(half):
        result.append(first_half[i])
        result.append(second_half[i])
    return result

# SUCCESSFUL
#Problem27 - Ztalloc Ecneuqes
def ztalloc(shape):
    prev_value = 1  # Start from the end (1)
    # Iterate through the shape string *in reverse*
    for i in range(len(shape)-1,-1,-1):
        if(shape[i] == 'd'):
            # 'd' = "double" (reverse of n/2)
            prev_value = prev_value * 2
        else:
            # 't' = "triple plus one" (reverse of (n-1)/3)
            prev_value = prev_value - 1
            # Check if (n-1) is divisible by 3
            if (prev_value % 3) != 0:
                return None  # Invalid sequence
            prev_value /= 3
            # Check if (n-1)/3 is even (invalid Collatz step)
            if((prev_value % 2 == 0)):
                return None
    return int(prev_value)  # Return the starting number

# SUCCESSFUL
#Problem28 - Count Divisibles In Range
def count_divisibles_in_range(start, end, n):
    # 'new' finds the largest multiple of n *strictly less than* start
    new = ((start - n) - (start % n))
    # 'diff' counts multiples between 'new' and 'end',
    # *excluding* the 'start' multiple if it exists
    diff = (((end - new) // n) - 1)
    # Return 'diff' + 1 if 'start' itself is divisible by n
    return diff + (1 if start % n == 0 else 0)

# SUCCESSFUL
#Problem29 - Bridge hand shape
def bridge_hand_shape(hand):
    # Stores counts for [Spades, Hearts, Diamonds, Clubs]
    result = [0] * 4
    # Iterate through each card (value, suit)
    for i in hand:
        if i[1] == 'spades':
            result[0] += 1  # Increment Spades
        elif i[1] == 'hearts':
            result[1] += 1  # Increment Hearts
        elif i[1] == 'diamonds':
            result[2] += 1  # Increment Diamonds
        else:
            result[3] += 1  # Increment Clubs
    return result

# SUCCESSFUL
#Problem30 - Milton Work point count
def milton_work_point_count(hand, trump = 'notrump'):
    points_value = 0
    # Dictionary to store card counts for each suit
    suits = {'spades': 0,'hearts': 0,'diamonds': 0,'clubs': 0}
    # Iterate through cards to count High Card Points (HCP)
    for card in hand:
        value, suit = card
        # Add points for high cards (A=4, K=3, Q=2, J=1)
        if value == 'jack':
            points_value += 1
        elif value == 'queen':
            points_value += 2
        elif value == 'king':
            points_value += 3
        elif value == 'ace':
            points_value += 4
        # Count the card for its suit
        suits[suit] += 1
    # Handle 4-3-3-3 distribution (subtract 1 point)
    if sorted(suits.values()) == [3, 3, 3, 4]:
        points_value -= 1
        return points_value
    # Iterate over suits to add points for suit length
    for suit, card_num in suits.items():
        # Add points for long suits (5, 6, 7+ cards)
        if card_num >= 7:
            points_value += 3
        elif card_num == 6:
            points_value += 2
        elif card_num == 5:
            points_value += 1
        # Add points for short suits (if trump is declared)
        if trump != 'notrump' and suit != trump:
            # Void (0 cards) = 5 points
            if card_num == 0:
                points_value += 5
            # Singleton (1 card) = 3 points
            elif card_num == 1:
                points_value += 3
    return points_value

# SUCCESSFUL
#Problem31 - Dibs to dubs 
def duplicate_digit_bonus(n):
    bonus, count = 0, 1  # Total bonus, current streak count
    string = str(n)  # Convert to string
    result = string[0]  # Track the previous digit
    # Loop from the second digit
    for e in range(1,len(string)):
        # Digit matches, continue streak
        if result == string[e]:
            count = count + 1  # Increment streak count
            # Streak ends *at* end of string
            if (e + 1) == len(string):
                bonus += 2 * (10**(count - 2))  # Add double bonus
        else:
            # Digit changes, streak broken
            if count >= 2:  # If a streak just ended
                bonus = bonus + 10**(count - 2)  # Add normal bonus
            count = 1  # Reset streak
        result = string[e]  # Update previous digit
    return bonus  # Return total

# SUCCESSFUL
#Problem32 - Reverse ascending sublists
def reverse_ascending_sublists(items):
    current = 0  # Start index of the current sublist
    # Loop through all items
    for num, item in enumerate(items):
        # Check for end of list OR end of ascending run
        if ((num + 1) >= len(items)) or (item >= items[num + 1]):
            # Reverse the sublist in-place
            items[current:num + 1] = items[current:num + 1][::-1]
            current = num + 1  # Set start of *next* sublist
    return items

# SUCCESSFUL
#Problem33 - Brussel’s choice
def brussels_choice_step(n, mink, maxk):
    result = []  # Store all possible outcomes
    string = str(n)
    length = len(string)
    # Loop through all possible lengths (k)
    for i in range(mink, maxk + 1):
        # Loop through all possible start positions (j)
        for j in range(0, length):
            # Stop if slice goes out of bounds
            if (j + i) > length:
                break
            # Get the number in the slice
            value = int(string[j:(j+i)])
            # Create new number by doubling slice
            temp = string[:j] + str(value * 2) + string[(i+j):]
            result.append(int(temp))
            # Check if slice is even
            if value % 2 == 0:
                # Create new number by halving slice
                temp = string[:j] + str(value // 2) + string[(i+j):]
                result.append(int(temp))
    result.sort()  # Sort the final list
    return result

# SUCCESSFUL
#Problem34 - Exact Change Only 
def give_change(amount, coins):
    change = []  # List to hold coins
    i = 0  # Current coin index
    while amount > 0:  # While change is still owed
        if amount >= coins[i]:  # If we can use the current coin
            amount -= coins[i]  # Subtract coin value
            change.append( coins[i] )  # Add coin to change list
        else:
            # Current coin is too large
            i += 1  # Move to the next smaller coin
    return change

# SUCCESSFUL
#Problem35 - Rooks On A Rampage
def safe_squares_rooks(n, rooks):
    # Assume all rows and columns are safe initially
    safe_columns = set(y for y in range(0, n))
    safe_rows = set(x for x in range(0, n))
    for x, y in rooks:  # Process each rook's position
        safe_columns.discard(y)  # Remove this column from safe set
        safe_rows.discard(x)  # Remove this row from safe set
        # If no safe rows or cols left, no safe squares
        if len(safe_rows) == 0 or len(safe_columns) == 0:
            return 0
    # Safe squares = (safe rows) * (safe columns)
    total_len = len(safe_columns) * len(safe_rows)
    return total_len

# SUCCESSFUL
#Problem36 - Iterated ordinal transform
def _get_ordinal_transform(seq):
    """Calculates the ordinal transform of a sequence."""
    counts = {}  # Stores running count of each item
    transform = []  # The resulting list
    # Loop through each item
    for item in seq:
        # Get count for this item (default 0), add 1
        new_count = counts.get(item, 0) + 1
        counts[item] = new_count  # Store updated count
        transform.append(new_count)  # Append the *new count*
    return transform
def ordinal_transform(seed, i):
    """
    Iteratively applies transform until list includes index 'i'.
    """
    current_seq = list(seed)  # Make a mutable copy
    # Loop until list is long enough (len > i)
    while len(current_seq) <= i:
        # Calculate transform of current list
        transform = _get_ordinal_transform(current_seq)
        # Append transform, doubling list length
        current_seq.extend(transform)
    # Return the element at the target index
    return current_seq[i]

# SUCCESSFUL
#Problem37 - So shall you sow
def oware_move(board, house):
    new_board = list(board)  # Create a mutable copy
    n = len(new_board)
    k = n // 2  # Midpoint (start of opponent's side)
    seeds_to_sow = new_board[house]  # Get seeds from picked house
    new_board[house] = 0  # Empty the picked house
    current_house = (house + 1) % n  # Start sowing in the next house
    # Loop for each seed
    for _ in range(seeds_to_sow):
        if current_house == house:  # Skip the original house
            current_house = (current_house + 1) % n
        new_board[current_house] += 1  # Drop a seed
        current_house = (current_house + 1) % n  # Move to next house
    last_sown_house = (current_house - 1 + n) % n  # Find where last seed landed
    capture_house = last_sown_house  # Start capture check from here
    # Loop backwards to capture
    while True:
        is_opponent_side = (k <= capture_house < n)  # Must be on opponent's side
        if not is_opponent_side:  # Stop if on our side
            break
        seeds_in_house = new_board[capture_house]
        is_capturable = (seeds_in_house == 2 or seeds_in_house == 3)  # Check for 2 or 3
        if not is_capturable:  # Stop if not 2 or 3
            break
        new_board[capture_house] = 0  # Capture (empty the house)
        capture_house = (capture_house - 1 + n) % n  # Move to previous house
    return new_board

# SUCCESSFUL
#Problem38 - Up for the count
def counting_series(n):
    """Finds the n-th (0-indexed) digit of 1234567891011..."""
    k = 1  # Digit-length (1-digit, 2-digit, etc.)
    count = 9  # Numbers in this block (9, 90, 900)
    base = 1  # Start number of block (1, 10, 100)
    while True:
        digits_in_block = count * k  # Total digits in this block
        if n < digits_in_block:  # Check if n is within this block
            break  # Found the block
        n -= digits_in_block  # Skip this block's digits
        k += 1  # Move to next digit-length
        count *= 10
        base *= 10
    # 'n' is now the index *within the current block*
    number_index = n // k  # Which number in the block (0-indexed)
    digit_index = n % k  # Which digit in that number (0-indexed)
    target_number = base + number_index  # The actual number
    digit = str(target_number)[digit_index]  # Get the digit
    return int(digit)

# SUCCESSFUL
#Problem39 - Verbos regulares
def conjugate_regular(verb, subject, tense):
    """Conjugates a regular Spanish -ar, -er, or -ir verb."""
    # Group equivalent subjects (él, ella, usted -> él)
    subject_map = {
        'yo': 'yo',
        'tú': 'tú',
        'él': 'él', 'ella': 'él', 'usted': 'él',
        'nosotros': 'nosotros', 'nosotras': 'nosotros',
        'vosotros': 'vosotros', 'vosotras': 'vosotros',
        'ellos': 'ellos', 'ellas': 'ellos', 'ustedes': 'ellos'
    }
    subject_group = subject_map[subject]
    # Future tense is special: add suffix to full infinitive
    if tense == 'futuro':
        future_suffixes = {
            'yo': 'é',
            'tú': 'ás',
            'él': 'á',
            'nosotros': 'emos',
            'vosotros': 'éis',
            'ellos': 'án'
        }
        return verb + future_suffixes[subject_group]
    # Suffix rules for present, preterite, and imperfect tenses
    conjugations = {
        'presente': {
            'ar': {
                'yo': 'o', 'tú': 'as', 'él': 'a',
                'nosotros': 'amos', 'vosotros': 'áis', 'ellos': 'an'
            },
            'er': {
                'yo': 'o', 'tú': 'es', 'él': 'e',
                'nosotros': 'emos', 'vosotros': 'éis', 'ellos': 'en'
            },
            'ir': {
                'yo': 'o', 'tú': 'es', 'él': 'e',
                'nosotros': 'imos', 'vosotros': 'ís', 'ellos': 'en'
            }
        },
        'pretérito': {
            'ar': {
                'yo': 'é', 'tú': 'aste', 'él': 'ó',
                'nosotros': 'amos', 'vosotros': 'asteis', 'ellos': 'aron'
            },
            'er': { # -er and -ir are identical
                'yo': 'í', 'tú': 'iste', 'él': 'ió',
                'nosotros': 'imos', 'vosotros': 'isteis', 'ellos': 'ieron'
            },
            'ir': {
                'yo': 'í', 'tú': 'iste', 'él': 'ió',
                'nosotros': 'imos', 'vosotros': 'isteis', 'ellos': 'ieron'
            }
        },
        'imperfecto': {
            'ar': {
                'yo': 'aba', 'tú': 'abas', 'él': 'aba',
                'nosotros': 'ábamos', 'vosotros': 'abais', 'ellos': 'aban'
            },
            'er': { # -er and -ir are identical
                'yo': 'ía', 'tú': 'ías', 'él': 'ía',
                'nosotros': 'íamos', 'vosotros': 'íais', 'ellos': 'ían'
            },
            'ir': {
                'yo': 'ía', 'tú': 'ías', 'él': 'ía',
                'nosotros': 'íamos', 'vosotros': 'íais', 'ellos': 'ían'
            }
        }
    }
    stem = verb[:-2]  # Get verb stem (e.g., "habl")
    ending = verb[-2:]  # Get verb ending (e.g., "ar")
    # Look up the correct suffix
    suffix = conjugations[tense][ending][subject_group]
    return stem + suffix

# SUCCESSFUL
#Problem40 - Hippity hoppity, abolish loopity
# SUCCESSFUL
#Problem40 - Hippity hoppity, abolish loopity
def _solve_1d(s1, d1, s2, d2):
    """Solves for t in a 1D collision: s1 + t*d1 == s2 + t*d2"""
    delta_s = s2 - s1  # Difference in start positions
    delta_d = d1 - d2  # Difference in velocities
    if delta_d != 0:
        # Case 1: Different speeds
        if delta_s % delta_d == 0:  # Check for integer solution
            t = delta_s // delta_d
            if t >= 0:  # Check for non-negative time
                return t
        return None  # No valid collision
    else:
        # Case 2: Same speeds
        if delta_s == 0:  # If same start, always collide
            return "ALWAYS"
        else:  # Parallel, never collide
            return None
def frog_collision_time(frog1, frog2):
    """Finds the first time t > 0 of a 2D collision."""
    (sx1, sy1, dx1, dy1) = frog1
    (sx2, sy2, dx2, dy2) = frog2
    # Solve for X and Y axes independently
    tx = _solve_1d(sx1, dx1, sx2, dx2)
    ty = _solve_1d(sy1, dy1, sy2, dy2)
    result = None
    if tx == "ALWAYS":
        # X always matches, collision based on Y
        result = ty
    elif ty == "ALWAYS":
        # Y always matches, collision based on X
        result = tx
    elif tx == ty:
        # X and Y collide at the same time
        result = tx
    # Check for valid collision time > 0
    if isinstance(result, int) and result > 0:
        return result
    else:
        # Catches None, "ALWAYS", or t=0
        return None

# SUCCESSFUL
#Problem41 - In space, no one can hear you bounce
def reach_corner(x, y, n, m, aliens):
    """
    Checks if a bouncing bishop can reach a corner
    without hitting an alien or getting in a loop.
    """
    # --- Setup ---
    alien_set = set(aliens)  # Use set for fast O(1) alien lookup
    corner_set = {(0, 0), (0, m - 1), (n - 1, 0), (n - 1, m - 1)}  # Define corners
    if (x, y) in alien_set:  # Can't start on an alien
        return False
    # --- Helper function for a single simulation ---
    def simulate_path(start_dx, start_dy):
        """
        Simulates one path. Returns True if corner,
        False if alien or loop.
        """
        cx, cy = x, y
        dx, dy = start_dx, start_dy
        # Track (x, y, dx, dy) states to find loops
        visited_states = set()
        while True:
            # 1. Check for infinite loop
            state = (cx, cy, dx, dy)
            if state in visited_states:
                return False  # Loop detected
            visited_states.add(state)
            # 2. Check for alien
            if (cx, cy) in alien_set:
                return False  # Hit an alien
            # 3. Check for corner (must be *after* alien check)
            if (cx, cy) in corner_set:
                return True  # Reached a safe corner
            # 4. Calculate next move, including bounces
            # Check for X-axis bounce
            if cx == 0 and dx == -1:    # Hit left wall
                dx = 1
            elif cx == n - 1 and dx == 1:  # Hit right wall
                dx = -1
            # Check for Y-axis bounce
            if cy == 0 and dy == -1:    # Hit top wall
                dy = 1
            elif cy == m - 1 and dy == 1:  # Hit bottom wall
                dy = -1
            # 5. Make the move
            cx += dx
            cy += dy
    # --- Main Logic ---
    # Try all four possible starting directions
    if simulate_path(1, 1):  # Down-Right
        return True
    if simulate_path(1, -1):  # Up-Right
        return True
    if simulate_path(-1, 1):  # Down-Left
        return True
    if simulate_path(-1, -1):  # Up-Left
        return True
    return False  # All four paths failed

# SUCCESSFUL
#Problem42 - Crack The Crag
def crag_score(dice):
    count = [0] * 6  # Count of each pip (1-6)
    result = [0] * 6  # Sum of pips (e.g., two 5s -> result[4] = 10)
    total_sum = 0  # Sum of all three dice
    max_score = 0  # Highest score found
    for i in range(3):  # Populate counts and sums
        count[dice[i] - 1] += 1
        result[dice[i] - 1] += dice[i]
        total_sum += dice[i]
    # Check for Crag (50 points)
    if (count[0] == 1 and count[5] == 2) or (count[2] == 1 and count[4] == 2) or (count[4] == 1 and count[3] == 2):
        max_score = 50
    # Check for sum 13 (26 points)
    elif total_sum == 13:
        max_score = 26
    # Check three-of-a-kind (25 points)
    elif count[0] == 3 or count[1] == 3 or count[2] == 3 or count[3] == 3 or count[4] == 3 or count[5] == 3:
        max_score = 25
    # Check low straight (20 points)
    elif count[0] == 1 and count[1] == 1 and count[2] == 1:
        max_score = 20
    # Check high straight (20 points)
    elif count[3] == 1 and count[4] == 1 and count[5] == 1:
        max_score = 20
    # Check odd straight (20 points)
    elif count[0] == 1 and count[2] == 1 and count[4] == 1:
        max_score = 20
    # Check even straight (20 points)
    elif count[1] == 1 and count[3] == 1 and count[5] == 1:
        max_score = 20
    else:
        # If no special hand, find max sum of pips
        for i in range(6):
            if max_score < result[i]:
                max_score = result[i]
    return max_score  # Return the highest score

# SUCCESSFUL
#Problem43 - Chirality
def is_left_handed(pips):
    """
    Determines if a die is left-handed based on a 3-pip
    clockwise corner reading.
    """
    # 1. Normalize pips (1/6->1, 2/5->2, 3/4->3)
    norm_map = {1: 1, 6: 1, 2: 2, 5: 2, 3: 3, 4: 3}
    norm_pips = tuple(norm_map[p] for p in pips)
    # 2. Check base order (rotations of (1, 2, 3) are left)
    left_base_orders = {(1, 2, 3), (2, 3, 1), (3, 1, 2)}
    base_is_left = norm_pips in left_base_orders
    # 3. Count "flips" (pips > 3)
    num_flips = sum(1 for p in pips if p > 3)
    is_even_flips = (num_flips % 2 == 0)
    # 4. Handedness flips if 'flips' is odd (XNOR logic)
    return base_is_left == is_even_flips

# SUCCESSFUL
#Problem44 - Do you reach many, do you reach one? 
def knight_jump(knight, start, end):
    """
    Determines if a k-dimensional knight can move from start to end
    in a single jump.
    """
    # Calculate absolute differences (deltas) for each dimension
    abs_deltas = [abs(end[i] - start[i]) for i in range(len(knight))]
    # Check if (sorted) deltas match (sorted) knight offsets
    return sorted(abs_deltas) == sorted(knight)

# SUCCESSFUL
#Problem45 - Fail while daring greatly
def josephus(n, k):
    """
    Simulates the Josephus problem for n people and a step size k.
    Returns the list of people in the order they are executed.
    """
    # Create the circle of people, 1-indexed
    people = list(range(1, n + 1))
    execution_order = []
    current_index = 0  # Starting position for counting
    # Loop while people remain in the circle
    while len(people) > 0:
        current_circle_size = len(people)
        # Calculate index to remove (handles wrap-around)
        index_to_remove = (current_index + (k - 1)) % current_circle_size
        # Remove person and add to execution list
        eliminated = people.pop(index_to_remove)
        execution_order.append(eliminated)
        # New "start" is the index we just removed (list shifts left)
        current_index = index_to_remove
    return execution_order

# SUCCESSFUL
#Problem46 - Scylla or Charybdis?
def scylla_or_charybdis(moves, n):
    """
    Finds smallest step size 'k' that causes a fall (reach +/- n)
    in the minimum number of steps.
    """
    min_steps_to_fall = float('inf')
    best_k = -1  # Store the best k found
    # Test every possible step size k
    for k in range(1, len(moves) + 1):
        position = 0
        steps_taken = 0
        # Simulate the path for this k, stepping by k
        for i in range(k - 1, len(moves), k):
            steps_taken += 1
            # Update position
            if moves[i] == '+':
                position += 1
            else:
                position -= 1
            # Check for a fall
            if abs(position) == n:
                # If this k fell faster, update min_steps and best_k
                if steps_taken < min_steps_to_fall:
                    min_steps_to_fall = steps_taken
                    best_k = k
                # Stop simulating this k (it already fell)
                break
    return best_k

# SUCCESSFUL
#Problem47 - Longest arithmetic progression
def arithmetic_progression(items):
    """
    Finds the longest arithmetic progression within the 'items' list.
    Handles tie-breaking by lowest start, then smallest stride.
    """
    n = len(items)
    item_set = set(items)  # Use set for fast O(1) lookups
    # Store (start, stride, length), default to 1-element AP
    best_prog = (items[0], 0, 1)
    # Iterate through all possible pairs (i, j)
    for i in range(n):
        for j in range(i + 1, n):
            start = items[i]
            stride = items[j] - start
            length = 2
            # Follow AP as long as next_val exists in the set
            next_val = items[j] + stride
            while next_val in item_set:
                length += 1
                next_val += stride
            # Check if this AP is better (tie-break logic)
            (best_start, best_stride, best_len) = best_prog
            if length > best_len:
                # New longest AP
                best_prog = (start, stride, length)
            elif length == best_len:
                # Tie-break: check start, then stride
                if start < best_start:
                    best_prog = (start, stride, length)
                elif start == best_start:
                    if stride < best_stride:
                        best_prog = (start, stride, length)
    return best_prog

# SUCCESSFUL
#Problem48 - Tukey's ninthers
def tukeys_ninthers(items):
    """
    Recursively finds the "median of medians of threes"
    (Tukey's ninther).
    """
    # Base case: list of 1 is its own median
    if len(items) == 1:
        return items[0]
    medians = []  # Store medians of triplets
    # Process the list in triplets
    for i in range(0, len(items), 3):
        triplet = items[i:i+3]
        # Find median of the triplet (sort/take middle)
        median_of_three = sorted(triplet)[1]
        medians.append(median_of_three)
    # Recursively call on the new list of medians
    return tukeys_ninthers(medians)

# SUCCESSFUL
#Problem49 - That’s enough of you!
def remove_after_kth(items, k=1):
    finalized_items = []  # List to return
    same_items = list(set(items))  # Get unique items (for indexing)
    # Count occurrences of each unique item
    number_of_items = [0]*len(same_items)
    # Iterate through the original list
    for i in range(len(items)):
        # Find the index of the current item in unique list
        index = same_items.index((items[i]))
        # Increment the count for this item
        number_of_items[index] = number_of_items[index] + 1
        # If this item's count is still <= k...
        if number_of_items[index] <= k:
            # ...add it to the result list
            finalized_items = finalized_items + [items[i]]
    return finalized_items
# SUCCESSFUL
#Problem50 - Three summers ago
def three_summers(items, goal):
    count = -1  # Outer loop 'anchor' pointer (a)
    # Iterate 'a' from start to end
    while count < len(items)-1:
        count = count + 1
        i = count + 1  # Middle pointer (b)
        last_element = len(items)-1  # Right pointer (c)
        # Two-pointer search (b, c)
        while i < last_element:
            # Sum of the three pointers (a+b+c)
            total = items[count] + items[i] + items[last_element]
            if total == goal:
                return True  # Found a match
            elif total < goal:
                # Sum too small, move left pointer (b) right
                i = i + 1
            elif total > goal:
                # Sum too large, move right pointer (c) left
                last_element = last_element - 1
    return False  # No match found after all checks

# SUCCESSFUL
#Problem51 - Between the soft and the NP–hard placedef
def verify_betweenness(perm, constraints):
    """
    Checks if a permutation satisfies all betweenness constraints.
    (a, b, c) is met if 'b' is between 'a' and 'c',
    regardless of 'a'/'c' order.
    """
    # 1. Create a {value -> index} map for O(1) position lookup
    inv_pos = {value: index for index, value in enumerate(perm)}
    # 2. Check every constraint
    for (a, b, c) in constraints:
        # Get the positions (indices) of each number
        pos_a = inv_pos[a]
        pos_b = inv_pos[b]
        pos_c = inv_pos[c]
        # Check if b's position is between a and c (in either order)
        is_between = (pos_a < pos_b < pos_c) or (pos_c < pos_b < pos_a)
        # If any constraint is violated, return False
        if not is_between:
            return False
    # All constraints were satisfied
    return True

# SUCCESSFUL
#Problem52 - Losing trick count
def losing_trick_count(hand):
    """Calculates the Losing Trick Count (LTC) for a bridge hand."""
    # Map top 3 cards to losers. 'x' includes Jack.
    loser_map = {
        '-': 0, 'A': 0, 'x': 1, 'Q': 1, 'K': 1,
        'AK': 0, 'AQ': 1, 'Ax': 1, 'KQ': 1, 'Kx': 1,
        'Qx': 2, 'xx': 2,
        'AKQ': 0, 'AKx': 1, 'AQx': 1, 'Axx': 2,
        'Kxx': 2, 'KQx': 1, 'Qxx': 2, 'xxx': 3
    }
    # Map card ranks to shorthand chars ('jack' -> 'x')
    rank_map = {
        'ace': 'A', 'king': 'K', 'queen': 'Q', 'jack': 'x',
        'ten': 'x', 'nine': 'x', 'eight': 'x', 'seven': 'x',
        'six': 'x', 'five': 'x', 'four': 'x', 'three': 'x', 'two': 'x'
    }
    # Sort order: A, K, Q, then x
    rank_sort_key = {'A': 1, 'K': 2, 'Q': 3, 'x': 4}
    # Group cards by suit
    suits_map = {
        'spades': [],
        'hearts': [],
        'diamonds': [],
        'clubs': []
    }
    # Populate suit map with shorthand ranks
    for rank, suit in hand:
        shorthand_rank = rank_map.get(rank, 'x')
        suits_map[suit].append(shorthand_rank)
    total_losers = 0
    # Process each suit
    for suit in ['spades', 'hearts', 'diamonds', 'clubs']:
        ranks = suits_map[suit]
        num_cards = len(ranks)
        if num_cards == 0:
            suit_losers = 0  # 0 losers for a void suit
        else:
            # Get top 3 (or fewer) cards, sorted
            sorted_ranks = sorted(ranks, key=lambda r: rank_sort_key[r])
            shorthand_top_3 = "".join(sorted_ranks[:3])
            # Find losers based on top 3 cards
            losers_from_map = loser_map[shorthand_top_3]
            # Cap losers at 3 or number of cards in suit
            suit_losers = min(losers_from_map, num_cards, 3)
        total_losers += suit_losers
    return total_losers

# SUCCESSFUL
#Problem53 - Domino cycle
def domino_cycle(tiles):
    length = len(tiles)  # Number of tiles
    if(len(tiles) == 0):  # Empty list is a valid cycle
        return True
    # Check if first (a) matches last (b) in (a,b)
    elif(tiles[0][0] == tiles[length-1][1]):
        # Iterate through adjacent tiles
        for i in range(length-1):
            # Check if end of one matches start of next
            if tiles[i][1] != tiles[i + 1][0]:
                return False  # Not a cycle
        # All adjacent tiles match
        return True
    else:
        # First and last don't match
        return False

# SUCCESSFUL
#Problem54 - Bulls and cows
import itertools
def _check_consistency(secret, guess, target_bulls, target_cows):
    """Helper: checks one secret against one guess."""
    bulls = 0
    cows = 0
    # Use sets for efficient cow count
    secret_set = set(secret)
    guess_set = set(guess)
    # 1. Count bulls (exact match)
    for i in range(4):
        if secret[i] == guess[i]:
            bulls += 1
    # 2. Count all common digits
    common_digits = len(secret_set.intersection(guess_set))
    # 3. Cows = common digits minus bulls
    cows = common_digits - bulls
    # Check if calculated counts match target
    return (bulls == target_bulls) and (cows == target_cows)
def bulls_and_cows(guesses):
    """Finds all valid secrets."""
    # 1. Generate all possible 4-digit permutations (1-9)
    digits = '123456789'
    possible_secrets = []
    for p in itertools.permutations(digits, 4):
        possible_secrets.append("".join(p))
    # 2. Filter possibilities using each guess
    current_list = possible_secrets
    for (guess_num, target_bulls, target_cows) in guesses:
        guess_str = str(guess_num)
        # Keep only secrets consistent with this guess
        current_list = [
            secret for secret in current_list
            if _check_consistency(
                secret, guess_str, target_bulls, target_cows
            )
        ]
    # 3. Return remaining secrets as integers
    return [int(s) for s in current_list]

# SUCCESSFUL
#Problem55 - Jealous vs. zealous
def othello_moves(othello, desdemona):
    """
    Finds all valid moves for Othello (player 1)
    against Desdemona (player 2).
    """
    my_pieces = set(othello)
    opp_pieces = set(desdemona)
    all_pieces = my_pieces.union(opp_pieces)  # Create sets for O(1) lookups
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0),  # All 8 directions (dx, dy)
                  (1, 1), (1, -1), (-1, 1), (-1, -1)]
    potential_squares = set()
    # 1. Find all empty squares adjacent to opponent pieces
    for (x, y) in opp_pieces:
        for (dx, dy) in directions:
            nx, ny = x + dx, y + dy
            if (0 <= nx <= 7 and 0 <= ny <= 7 and
                (nx, ny) not in all_pieces):
                potential_squares.add((nx, ny))
    valid_moves = []  # List to store valid (x, y, flips) tuples
    # 2. Check each potential move
    for (x, y) in potential_squares:
        total_flips = 0
        # 3. Check all 8 directions from this square
        for (dx, dy) in directions:
            flips_in_this_dir = 0
            # Start one step away
            cx, cy = x + dx, y + dy
            # 4. Walk along the line of opponent pieces
            while (cx, cy) in opp_pieces:
                flips_in_this_dir += 1
                cx += dx
                cy += dy
            # 5. If line ends in one of my pieces, it's valid
            if (0 <= cx <= 7 and 0 <= cy <= 7 and
                (cx, cy) in my_pieces and 
                flips_in_this_dir > 0):
                total_flips += flips_in_this_dir
        # 6. If this move flips anything, add to list
        if total_flips > 0:
            valid_moves.append((x, y, total_flips))
    # 7. Sort by flips (desc), then x, then y
    valid_moves.sort(key=lambda move: (-move[2], move[0], move[1]))
    return valid_moves









