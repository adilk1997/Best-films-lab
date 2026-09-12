# Best Films

A Django web app for cataloguing films and writing reviews for them.

## About

Best Films lets users browse a catalogue of films, view each film's details, and add reviews with a star rating and comment. Built as a Django CRUD lab using models, views and templates with a relational (one-to-many) data model between films and reviews.

## Features

- Browse a list of all films.
- View a film's details (title, director, description, year, rating) along with its reviews.
- Add a review to a film with a date, a 1-5 rating (Terrible to Masterpiece) and a comment.
- Add new films to the catalogue.
- Static About page.

## Technologies Used

- Python
- Django
- SQLite
- HTML & CSS

## Data Model

- **Film**: title, director, description, year, rating.
- **Review**: date, score (1-5), comment, linked to a Film (one-to-many).

## Next Steps

- Add edit and delete functionality for films and reviews.
- Add user authentication so reviews can be tied to individual users.
- Add search and filtering by director, year or rating.

## Attributions

- Project built using General Assembly course materials.
