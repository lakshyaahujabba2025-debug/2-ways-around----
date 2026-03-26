const express = require('express');
const sqlite3 = require('sqlite3').verbose();
const cors = require('cors');
const bodyParser = require('body-parser');
const path = require('path');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors());
app.use(bodyParser.json());
app.use(express.static(path.join(__dirname, './')));

// Database setup
const db = new sqlite3.Database('./database.sqlite', (err) => {
    if (err) {
        console.error('Error opening database:', err.message);
    } else {
        console.log('Connected to the SQLite database.');
        initializeDatabase();
    }
});

function initializeDatabase() {
    db.serialize(() => {
        // Blogs table
        db.run(`CREATE TABLE IF NOT EXISTS blogs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            tagline TEXT,
            image TEXT,
            views INTEGER DEFAULT 0,
            category TEXT,
            intro_text TEXT
        )`);

        // Comments table
        db.run(`CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            blog_id INTEGER,
            author TEXT,
            text TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (blog_id) REFERENCES blogs (id)
        )`);

        // Seed initial data if empty
        db.get("SELECT COUNT(*) as count FROM blogs", (err, row) => {
            if (row.count === 0) {
                const initialBlogs = [
                    { name: 'DELHI', tagline: 'A Tale of Two Cities', image: 'assets/delhi.jpg', category: 'dual-perspective', intro_text: 'Experience the chaos of Old Delhi and the grandeur of New Delhi.' },
                    { name: 'VARANASI', tagline: 'The Spiritual Duality', image: 'assets/varanasi.jpg', category: 'dual-perspective', intro_text: 'Witness life and death coexist on the banks of the sacred Ganges.' },
                    { name: 'MUMBAI', tagline: 'Dreams vs Reality', image: 'assets/mumbai.jpg', category: 'dual-perspective', intro_text: 'From coastal skylines to the bustling heart of dreams.' }
                ];

                const stmt = db.prepare("INSERT INTO blogs (name, tagline, image, category, intro_text) VALUES (?, ?, ?, ?, ?)");
                initialBlogs.forEach(blog => {
                    stmt.run(blog.name, blog.tagline, blog.image, blog.category, blog.intro_text);
                });
                stmt.finalize();
            }
        });
    });
}

// API Endpoints
app.get('/api/blogs', (req, res) => {
    db.all("SELECT * FROM blogs", [], (err, rows) => {
        if (err) {
            res.status(500).json({ error: err.message });
            return;
        }
        res.json(rows);
    });
});

app.get('/api/blogs/:id', (req, res) => {
    db.get("SELECT * FROM blogs WHERE id = ?", [req.params.id], (err, row) => {
        if (err) {
            res.status(500).json({ error: err.message });
            return;
        }
        res.json(row);
    });
});

app.post('/api/blogs/:id/view', (req, res) => {
    db.run("UPDATE blogs SET views = views + 1 WHERE id = ?", [req.params.id], function(err) {
        if (err) {
            res.status(500).json({ error: err.message });
            return;
        }
        res.json({ message: 'View count incremented' });
    });
});

app.get('/api/blogs/:id/comments', (req, res) => {
    db.all("SELECT * FROM comments WHERE blog_id = ? ORDER BY timestamp DESC", [req.params.id], (err, rows) => {
        if (err) {
            res.status(500).json({ error: err.message });
            return;
        }
        res.json(rows);
    });
});

app.post('/api/blogs/:id/comments', (req, res) => {
    const { author, text } = req.body;
    db.run("INSERT INTO comments (blog_id, author, text) VALUES (?, ?, ?)", [req.params.id, author, text], function(err) {
        if (err) {
            res.status(500).json({ error: err.message });
            return;
        }
        res.json({ id: this.lastID, message: 'Comment added' });
    });
});

app.get('/api/analytics', (req, res) => {
    db.all("SELECT name, views FROM blogs ORDER BY views DESC", [], (err, rows) => {
        if (err) {
            res.status(500).json({ error: err.message });
            return;
        }
        const totalViews = rows.reduce((acc, row) => acc + row.views, 0);
        res.json({ totalViews, blogViews: rows });
    });
});

app.listen(PORT, () => {
    console.log(`Server is running on http://localhost:${PORT}`);
});
