"""The books on /best-books-for-kids-in-india/: shelves by age, then by kind. Each book is (title, author, why, from_india).
Links are Amazon.in searches for the title and author, so they never go dead when a listing changes."""

AMAZON_TAG = ''   # an Amazon Associates tag, if the founder joins the programme: it is added to every link and a disclosure is shown

SHELVES = [
    ('ages-3-5', 'Ages 3 to 5: read-aloud and picture books', [
        ('Picture books', [
            ('The Very Hungry Caterpillar', 'Eric Carle', 'Counting, days of the week and a small creature that changes. Chewable, rereadable.', False),
            ('The Gruffalo', 'Julia Donaldson and Axel Scheffler', 'A rhyming tale of a clever mouse. Children join in by the third reading.', False),
            ('Handa\'s Surprise', 'Eileen Browne', 'A girl carries fruit through the savannah, and the animals have their own plans.', False),
            ('Why Why Girl', 'Mahasweta Devi, illustrated by Tapas Guha', 'A girl who asks "why?" about everything. A Tulika Books favourite.', True),
            ('Following My Paint Brush', 'Dulari Devi', 'The story of Mithila artist Dulari Devi, told for young readers by Tulika Books.', True),
            ('Mayil Will Not Be Quiet', 'Niveditha Subramaniam', 'A loud, happy girl who will not be hushed. Warm and funny.', True)]),
        ('Rhymes and poems', [
            ('The Crescent Moon', 'Rabindranath Tagore', 'Tagore\'s poems about childhood, still fresh a century on. Read a few aloud.', True),
            ('Where the Sidewalk Ends', 'Shel Silverstein', 'Funny, odd poems that make children want to write their own.', False)])]),
    ('ages-6-7', 'Ages 6 to 7: early readers and first chapter books', [
        ('Early readers and chapter books', [
            ('The Magic Tree House series', 'Mary Pope Osborne', 'A treehouse takes two children to dinosaurs, pyramids and more. Short chapters.', False),
            ('Nate the Great', 'Marjorie Weinman Sharmat', 'A small detective and easy mysteries, ideal for a child reading alone for the first time.', False),
            ('The Blue Umbrella', 'Ruskin Bond', 'A short, gentle story of a hill girl and a blue umbrella. Beautiful first Ruskin Bond.', True),
            ('The Magic Drum and Other Favourite Stories', 'Sudha Murty', 'Short stories with a quiet moral and a lot of heart.', True),
            ('Grandma\'s Bag of Stories', 'Sudha Murty', 'Grandma tells children tales from across India. Good for reading together.', True)]),
        ('Stories from India', [
            ('Tales from the Panchatantra', 'Amar Chitra Katha', 'The classic animal fables in comic form. Children return to them for years.', True),
            ('One Grain of Rice', 'Demi', 'A clever girl and a king in a mathematical folktale from India.', True)]),
        ('Science and nature', [
            ('Ada Twist, Scientist', 'Andrea Beaty', 'A girl whose questions never stop. A good start for young scientists.', False),
            ('National Geographic Little Kids First Big Book of Why', 'Amy Shields', 'Short, clear answers to the questions young children ask.', False)])]),
    ('ages-8-10', 'Ages 8 to 10: chapter books, science, maths and history', [
        ('Chapter books and novels', [
            ('Malgudi Days', 'R. K. Narayan', 'Stories of a small South Indian town, funny and affectionate. Many are short enough for one sitting.', True),
            ('Rusty, the Boy from the Hills', 'Ruskin Bond', 'A boy growing up in the foothills, told with warmth and humour.', True),
            ('The Daughter from a Wishing Tree', 'Sudha Murty', 'Four stories of courage and kindness, with Indian settings throughout.', True),
            ('Charlotte\'s Web', 'E. B. White', 'A spider, a pig and a barn. A story about friendship and loss.', False),
            ('Matilda', 'Roald Dahl', 'A very clever girl, a very awful school, and a love of reading.', False),
            ('The Wild Robot', 'Peter Brown', 'A robot stranded on an island learns to live with the animals.', False)]),
        ('Science and curiosity', [
            ('The Usborne Children\'s Encyclopedia', 'Usborne', 'A reliable general reference to browse together or alone.', False),
            ('Rosie Revere, Engineer', 'Andrea Beaty', 'A shy inventor who learns that failing is part of building.', False),
            ('Women in Science: 50 Fearless Pioneers', 'Rachel Ignotofsky', 'Fifty scientists, with illustrations. Read a page a day.', False),
            ('Wings of Fire (Special Edition for Young Adults)', 'A. P. J. Abdul Kalam', 'A scientist from Rameswaram on rockets, teachers and perseverance.', True)]),
        ('Maths and puzzles', [
            ('Figuring: The Joy of Numbers', 'Shakuntala Devi', 'The famous mental calculator on how numbers behave.', True),
            ('Puzzles to Puzzle You', 'Shakuntala Devi', 'Short puzzles to try over tea. Good for thinking aloud.', True),
            ('The Number Devil', 'Hans Magnus Enzensberger', 'A boy who hates maths meets a devil who makes it fun.', False),
            ('Math Curse', 'Jon Scieszka and Lane Smith', 'A child sees maths problems in everything. Funny and clever.', False),
            ('The Man Who Counted', 'Malba Tahan', 'A calculator wanders the desert solving puzzles, with a nod to Arabic mathematics.', False)]),
        ('History and the world', [
            ('Letters from a Father to His Daughter', 'Jawaharlal Nehru', 'Letters on the Earth, life and early people, written to a ten-year-old.', True),
            ('A Little History of the World', 'E. H. Gombrich', 'The sweep of history, told as a story.', False),
            ('The Story of the World, Volume 1', 'Susan Wise Bauer', 'A homeschool favourite: ancient times, told as stories with activities.', False),
            ('Amar Chitra Katha: Great Indians and Freedom Fighters', 'Amar Chitra Katha', 'Illustrated lives of people who shaped India. A gateway to history.', True),
            ('Horrible Histories', 'Terry Deary', 'Funny and gruesome, and children remember it. Treat it as a starter, then read deeper.', False)])]),
]
