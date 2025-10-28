python cowsay.py [MESSAGE]

**Example:**
```bash
python cowsay.py "Hello World"

**Output:**
Hello World
    \
     \
      \
        ^__^
        (oo)\_______
        (__)\       )\/\
            ||----w |
            ||     ||

### 2. Specify a Character

To have a specific character say a message, use the `-n` flag, followed by the character's name, and then your message.

**Command:**
```bash
python cowsay.py -n [CHARACTER_NAME] [MESSAGE]

**Example:**
```bash
python cowsay.py -n kitteh "Meow"

**Output:**
Meow
    \
     \
      \
       ("`-'  '-/") .___..--' ' "`-.
         ` *_ * )    `-.   (      ) .`-.   .__. `)
         (_Y_.) ' ._   )   `._` ;  `` -. .-
      _.. `--'_..-_/   /--' _ .' ,4
   ( i l ),-''  ( l i),'  ( ( ! .-'

If you specify a character that does not exist, the program will notify you:

```bash
$ python cowsay.py -n dragon "Roar"
Could not find dragon cow!

### 3. List Available Characters

To see a list of all available characters, use the `-l` flag.

**Command:**
```bash
python cowsay.py -l

**Output:**
Cows available: heifer kitteh

## File Structure

* `cowsay.py`: The main entry point for the application. It parses command-line arguments and orchestrates the program's logic.
* `cow.py`: Defines the `Cow` class, which acts as a data model to store a character's `name` and ASCII `image`.
* `heifer_generator.py`: Contains the `get_cows()` function. This function is responsible for instantiating and returning the list of all available `Cow` objects.

---

I've generated the `README.md` file for you. You can copy and paste the content from the file block directly into your repository. Let me know if you need any other changes!
