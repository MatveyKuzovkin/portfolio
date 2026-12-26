CREATE TABLE books (
    id INTEGER PRIMARY KEY,
    title TEXT,
    author TEXT,
    year INTEGER
);

INSERT INTO books (title, author, year) VALUES
    ('The Hobbit', 'J. R. R. Tolkien', 1937),
    ('Dune', 'Frank Herbert', 1965),
    ('The Martian', 'Andy Weir', 2011);

SELECT title, year FROM books
WHERE year > 1950
ORDER BY year;
