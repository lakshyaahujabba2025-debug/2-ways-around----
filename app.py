import sqlite3
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__, static_folder='./')
CORS(app)

DATABASE = 'database.sqlite'

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with app.app_context():
        db = get_db()
        cursor = db.cursor()
        
        # Blogs table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS blogs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                tagline TEXT,
                image TEXT,
                views INTEGER DEFAULT 0,
                category TEXT,
                intro_text TEXT
            )
        ''')
        
        # Comments table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                blog_id INTEGER,
                author TEXT,
                text TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (blog_id) REFERENCES blogs (id)
            )
        ''')
        
        # Seed initial data if empty or mismatch
        cursor.execute("SELECT COUNT(*) as count FROM blogs")
        count = cursor.fetchone()['count']
        if count != 9:
            # Clear existing if any (since we want a specific new set)
            cursor.execute("DELETE FROM blogs")
            cursor.execute("DELETE FROM sqlite_sequence WHERE name='blogs'")
            
            surat_blog_html = """<h3>Surat: Dual Desires of an Indulgent City — Where Industry Meets Decadence</h3>
<br>
<h4>Introduction:</h4>
<p>Surat in Gujarat is one of the fastest-growing cities in India and is famous for its diamond and textile industries. Yet another equally potent identity exists beyond its economic might —its deeply rooted food culture.</p>
<p>This post lists how Surat can be viewed through two different lenses:</p>
<ul>
<li>A city defined by industry and discipline</li>
<li>A city that flourishes through food, leisure and community</li>
</ul>
<p>Together, they provide an urban life experience like few others.</p>
<br>
<h4>Aspect One: The Industrial Backbone of Surat:-</h4>
<p>Surat is a significant economy booster for India. The training data also has recent information up until October 2023. Except for these, there are textile markets in surat that sells fabric on a larger scale.</p>
<p>The areas centering around commercial hubs and historical sites such as Surat Castle showcase the city’s history of resilience and growth. Once a bastion for defense, the fort now is an emblem of how Surat has invariably changed the course with changing times.</p>
<p>In this aspect, Surat is:</p>
<ul>
<li>Fast-paced and goal-oriented</li>
<li>Economically driven</li>
<li>Focused on growth</li>
</ul>
<br>
<h4>Aspect Two: The Food Capital of Joy:</h4>
<p>Surat is known for its lively food scene, which is very different from its industrial side. In the evening, the city comes to life, and the streets turn into open-air food courts full of locals and tourists.</p>
<p>Some of the most popular dishes in the area are:</p>
<ul>
<li>Locho is a soft, savoury treat that only exists in the city.</li>
<li>Surti Undhiyu is a seasonal dish, while Ghari is very popular during festivals.</li>
</ul>
<p>People go to public places like Gopi Talav to eat, but they also go there to relax and connect with others.</p>
<p>In this way, Surat is:</p>
<ul>
<li>Calm and social</li>
<li>Tasty and different</li>
<li>Strongly based on tradition</li>
</ul>
<br>
<h4>Hidden Food Spots in Surat (Local Favorites):</h4>
<p>Surat's true food identity is in its lesser-known places, not just its famous ones:</p>
<ul>
<li><strong>Rander Area Street Food Lanes:</strong> Famous for real non-vegetarian food and a culture of eating late at night</li>
<li><strong>Bhagal Night Stalls:</strong> A secret heaven for cheap snacks and quick meals</li>
<li><strong>Nanpura Local Eateries:</strong> Small, family-run restaurants that serve traditional Surti food</li>
<li><strong>Athwa Lines Street Vendors:</strong> College students love them for their cheap and tasty food.</li>
</ul>
<p>Tourist guides may not always list these places, but locals love them very much.</p>
<br>
<h4>Where the City Slows Down: Beaches & Cafés:</h4>
<p>There are places in Surat where it can breathe, even in a city known for speed.</p>
<p>Going to Dumas Beach is a whole different experience. The dark sand and calming sea breeze make it a popular getaway for locals. Dumas Beach is the peaceful side of Surat, where the city stops. You can take a quiet walk, eat street food by the water, or just watch the sun set.</p>
<p>Surat's growing café culture adds to this softer side. Students and young professionals love to hang out at places like Meraki The Coffee House, The Gallery Cafe, and Livestream Cafe. These cafés are more than just places to get coffee. They're also places to relax, hang out, work, and be creative.</p>
<br>
<h4>Conclusion: One City, Two Appetites:</h4>
<p>There are many differences in Surat. It is both quick and calm, strict and easygoing. For one person, it's a place to plan for the future; for another, it's a place to enjoy the present.</p>
<p>It's not just Surat's industries or food that make it special; it's the way it balances them both. It shows that a city can be both busy and happy at the same time.</p>
<p>Surat doesn't have to choose between comfort and ambition; it has both.</p>"""


            delhi_blog_html = """<h3>Delhi: A City of Contrasts — Where Power Breathes and Chaos Lives</h3>
<br>
<p>You'll go visit a lot of places & then there are certain places that you feel delhi is one of them, not only is this city India's capital but also a mixture of different layers, generations, centuries overlap and coexist. Mughal domes stand tall beside colonial boulevards, while glass skyscrapers rise too., it is where india is actually felt, experienced not just governed.</p>
<p>At one place Delhi is a city of power, culture, discipline, legacy, on the other hand it is loud, bold, lively & unapologetically real.</p>
<p>To actually understand delhi lets look at it through two different lenses:</p>
<ul>
<li>The Delhi of authority, history, and ambition</li>
<li>The Delhi of food, chaos, and culture</li>
</ul>
<br>
<h4>Aspect One: The Seat of Power — Structured, Historic, Unyielding</h4>
<p>Delhi feels very noisy but, there lies a slight stillness that you can't get over. It lies in the central part of Delhi, where everything feels intentional, almost as if the city is holding its breath. It's there in the quiet authority of Rashtrapati Bhavan, where decisions that shape millions of lives are made behind closed doors, that's where Delhi feels different. Whereas as you pass India gate there’s a quiet sense of pride in the air. Families walk slowly, lights glow softly, and for a moment, the noise of the city fades. Reminding us of sacrifice, history, & everything the country has carried to get here. And the Parliament House, commanding, and steady. It stands as a symbol of debate, decisions, and democracy in motion. The towering walls of the Red Fort holding memories, witnessed empires rise and fall, heard echoes of royal processions, and finally the voice of independence ringing through its gates. Time moves, but history doesn't.</p>
<br>
<h4>Aspect two: The Delhi of People</h4>
<p>If Delhi’s mornings belong to power and discipline, its evenings belong to its people. As the sun sets, the city softens. Noise turns into laughter, and the streets come alive in a way that feels almost personal. Walking through Chandni Chowk, you’ll find more than just food, you'll find stories. People sharing plates, vendors calling out, families gathered in tiny corners, all connected by something as simple as a craving. What truly makes it special, though, is the people. Delhi may feel too much at first, but there lies a warmth that surprises you. Strangers help you, making you feel at home in the most unexpected ways. There’s a quiet comfort in the very small gestures people do. Everything here is celebrated loudly and wholeheartedly. Be it festivals, small wins, or just an evening out, the city doesn’t hold back. It laughs louder, eats more, and lives every moment fully. And somewhere in all this chaos, Delhi doesn’t just exist, it embraces you.</p>
<br>
<h4>The Real Delhi Lives Here</h4>
<p>While iconic places give Delhi its fame, its true essence lies in the balance between the well known and the quietly loved. Connaught Place CP, as every Delhiite calls it. its white colonial pillars, and endless cafés, it feels almost cinematic. Whether it’s late-night walks, spontaneous shopping, CP carries a charm that never fades. It’s where Delhi feels both classic and modern at the same time. Majnu Ka Tila feels like a hidden escape, almost like stepping into a different world within Delhi. Tucked away in a small, square-like cluster of narrow lanes, it carries a Pan Asian charm that sets it apart from the rest of the city. With prayer flags fluttering softly, low-lit cafés tucked into corners, and the comforting aroma of Tibetan and Korean food drifting through the air, It’s not grand or overwhelming, it’s intimate. Hudson Lane is full of youthful chaos, students laughing, cafés overflowing, and evenings that stretch endlessly. It’s messy, loud, and full of life in the best way. Lajpat Nagar Streets are a burst of color and craving. Here you just follow your instincts, moving from one stall to another, letting the city decide for you. Kamla Nagar carries a certain warmth, familiar, comforting, and effortlessly lively. Together, these places create a Delhi that is layered and alive. Then there’s Hauz Khas Village, where Delhi’s nightlife truly comes alive. Overlooking the lake and ruins, it’s a mix of aesthetic cafés, music, and that slightly chaotic, slightly magical energy of nights that turn into memories.</p>
<br>
<h4>Where Delhi Slows Down: Quiet Corners in a Restless City</h4>
<p>For a city that never stops, Delhi knows how to pause. In Lodhi Garden, mornings feel gentle sunlight filtering through old trees, strangers passing quietly, the world slowing down just enough to breathe. At Humayun's Tomb, time feels still. The silence, the symmetry, the weight of history, it all settles around you, calm and unhurried. And Khan Market, the chaos fades into quiet conversations and lingering cups of coffee. Here, Delhi isn’t loud, It’s gentle. Almost… intimate.</p>
<br>
<p>Delhi is not a city you simply understand, it’s a city you carry. It is chaos and calm, noise and silence, ambition and comfort, all existing together, without apology. People come here chasing dreams, careers, a version of themselves they haven’t met yet. And somewhere between crowded streets and quiet corners, they find pieces of it. Because Delhi doesn’t just show you who it is, it changes who you are. It teaches you to move faster, feel deeper, live louder, celebrate bigger and somehow, also pause. And when you leave, you don’t really leave. A part of Delhi stays with you in the late-night cravings, in the noise you begin to miss, in the memories that feel a little too alive. Because once Delhi becomes a part of your story, it never really lets you go.</p>"""
            ahmedabad_blog_html = """<h3>Ahmedabad: A City of Living Heritage — Where Tradition Shapes Tomorrow</h3>
<br>
<p>“Ahmedabad is a city which doesn’t shout, but leaves a mark”. This city which has grown over a long period of time has a unique vibrancy it mixes culture, enterprise and simplicity. It is not just a place one visits, it is a place one experiences through its people, its streets and its traditions.</p>
<br>
<h4>Aspect One: The Legacy of Heritage</h4>
<p>Its old soul is Ahmedabad’s historic city center. At the heart of Ahmedabad lies its historic soul, Old Ahmedabad, a UNESCO World Heritage City – traditional housing clusters that speak of community and architectural excellence. This walk through the narrow lanes is like taking a tour through a museum that’s still alive.</p>
<p>This peaceful ashram embodies the values of simplicity and toughness and was home to Mahatma Gandhi. Landmarks like Sidi Saiyyed Mosque represent the intricate craftsmanship which defines the city’s artistic heritage.</p>
<p>This side of Ahmedabad city is:</p>
<ul>
<li>Old Ahmedabad</li>
<li>Community-oriented and focused on traditions</li>
<li>Heavy with culture and significance</li>
</ul>
<br>
<h4>Aspect Two: The Spirit of Enterprise</h4>
<p>Ahmedabad is equally well known for its entrepreneurial mindset. Often regarded as the commercial hub of Gujarat, the city thrives on industries ranging from textile to modern startups. Its urban growth can be seen in sectors like SG Highway, which houses malls, offices, and other infrastructure.</p>
<p>However, even in its modernization, Ahmedabad does not lose its authenticity. Markets such as Law garden keep the bandhani, handicrafts and spirit of Gujarati workmanship alive.</p>
<p>This side of Ahmedabad city is:</p>
<ul>
<li>Growth-oriented and business-driven</li>
<li>Rooted in core local values</li>
<li>Incarnating a mix of the old and the new</li>
</ul>
<br>
<h4>The Cultural & Culinary Essence</h4>
<p>Ahmedabad’s culture is reflected well in its festivals. The city is converted into several dance floors for Garba music that celebrates life in the unmatched enthusiasm of Navratri.</p>
<p>Food here is a reflection of warmth and hospitality:</p>
<ul>
<li>Dhokla – flavorful, light</li>
<li>Khandvi — delicate and different</li>
<li>Fafda with jalebi — a popular favorite in celebrations</li>
</ul>
<p>Corners of street food and local eateries are not just about eating — it is about sharing moments.</p>
<br>
<h4>Where the City Slows Down</h4>
<p>Owing to Ahmedabad’s layout you should be able to find spots that offer tranquility and a sense of spiritual connection. Ahmedabad city “has spaces for silence and solitude,” as evenings along the Sabarmati Riverfront and heritage walks through the old city offer a spiritual retreat from the busyness of daily life.</p>
<br>
<h4>Conclusion: A City Rooted in Identity</h4>
<p>Ahmedabad does not rush, it grows at its own pace without losing touch with its traditions and heritage while still allowing itself to modernize. In Ahmedabad, traditions are not left behind but are taken into the future. Ahmedabad doesn’t try to impress—it simply stays true to itself and that is what makes it unforgettable.</p>"""
            mumbai_blog_html = """<h3>Mumbai: A City That Never Pauses — Where Dreams Meet Reality</h3>
<br>
<p>Mumbai is not just a city but also an unending beat. Mumbai is a “City of Dreams” where millions of dreams live, each different recipe for success is sought out. Mumbai is always on the tick, a varied pulse running at a fast and furious pace, from the moment the sun rises over the Arabian Sea and long after darkness has set in and the city is still humming with activity.</p>
<br>
<h4>Aspect One: The Pulse of Ambition</h4>
<p>It is a leading city in India’s financial and entertainment industry. It hosts Bombay Stock exchange and iconic Bollywood making it a magnet for dreamers, entrepreneurs and artists alike. The skyline of Bandra-Kurla Complex mirrors modern India – glass towers, corporate hubs, and global businesses tailoring the future.</p>
<p>This side of Mumbai features:</p>
<ul>
<li>A fast city and opportunities</li>
<li>Multicultural and globally networked</li>
<li>Hustle and resilience are central to it</li>
</ul>
<p>Yet, even within this rush, the city never loses its personal touch. Local trains filled with commuters, roadside vendors offering cutting chai, and strangers offering assistance to each other, this is where ambition meets community.</p>
<br>
<h4>Aspect Two: The Soul of the Streets</h4>
<p>Mumbai corporate energy gives way to a cultural and emotional level as well. Historic Gateway of India stands as a reminder of its colonial past and Marine Drive serves as a calming escape where the city slows down, if just for a second.</p>
<p>Food is the core of Mumbai’s identity:</p>
<ul>
<li>Vada Pav — the city’s emblematic fast food</li>
<li>Pav Bhaji — a buttery street favorite</li>
<li>Bombay Sandwich — simple but nostalgic</li>
</ul>
<p>No other thing brings the city together like festivals. The grandeur of Ganesh Chaturthi turns Mumbai into a pulsating living organism functioning on faith, art, and a spirit of togetherness.</p>
<p>The side of Mumbai city can be categorized as follows:</p>
<ul>
<li>Emotionally charged and community based</li>
<li>Tradition bound but modern at the same time</li>
</ul>
<br>
<h4>Where the City Breathes</h4>
<p>Mumbai also has quieter parts to it amidst the chaos. Sunsets at Marine Drive, early mornings at Juhu Beach, and heritage walks through Colaba offer moments of reflection.</p>
<br>
<h4>Conclusion: A City of Endless Motion</h4>
<p>Mumbai thrives on contrast—dreams and struggles, speed and stillness, and individuality and togetherness. It is a place where people come to be somebody and in the process be part of something. The city does not slow down for anyone, it just takes you along with it.</p>"""
            goa_blog_html = """<h3>Goa: A Tale of Two Worlds — Where Serenity Meets Celebration</h3>
<br>
<p>Goa is often seen as India’s ultimate beach destination, famous for its parties and vibrant nightlife. But beyond this popular image lies another side—calm, cultural, and deeply rooted in tradition.</p>
<br>
<h4>1. The Lively Goa: Beaches, Travel & Nightlife</h4>
<p>The modern identity of Goa is centered around tourism. Baga Beach and Calangute Beach are always alive with tourists engaging in water activities, music, and beach shacks.</p>
<p>The essence of traveling through this part of Goa is all about freedom, where tourists can rent scooters and explore the coastal roads, moving from one beach to another. The nightlife is also very energetic, with parties, clubs, and live music creating the perfect festive atmosphere.</p>
<p>This part of Goa is all about excitement, youth, and modern tourism.</p>
<br>
<h4>2. The Serene Goa: Culture & Heritage</h4>
<p>On the other side, Goa has a peaceful and spiritual charm. Places like Old Goa have beautiful churches like Basilica of Bom Jesus, reflecting the Portuguese influence.</p>
<p>The traditional Goan homes, peaceful villages, and markets depict a relaxed lifestyle. Festivals, music, and art are part of the rich culture of Goa, which reflects both Indian and Portuguese influences.</p>
<p>This side of Goa reflects peace, calmness, and culture.</p>
<br>
<h4>3. Food: A Fusion of Flavours</h4>
<p>Goan cuisine is the perfect example of its dual nature. On one hand, there are spicy and delicious seafood dishes such as fish curry and prawn dishes. On the other hand, there are the Portuguese-inspired Goan Vindaloo and Bebinca. Street food and beach shacks provide the convenience of eating on the go, whereas home food provides the authenticity of the local experience.</p>
<br>
<h4>4. Hidden Gems: Beyond the Crowd</h4>
<p>While popular beaches are full of tourists, there are other hidden places in Goa that can be explored in peace.</p>
<ul>
<li>Butterfly Beach - calm and picturesque</li>
<li>Divar Island - unspoiled village atmosphere</li>
<li>Arvalem Waterfalls - nature in solitude</li>
</ul>
<p>These hidden spots of Goa offer a different side of this beautiful state.</p>
<p>What is special about Goa is that there is this balance and harmony between these two aspects. Tourists come here for fun and adventure, and locals continue to lead their lifestyle and tradition.</p>
<p>Thus, there is this balance and harmony that is special and different from other places.</p>
<br>
<h4>Conclusion:</h4>
<p>Goa is not just a party destination, nor is it just a quiet getaway. In fact, Goa is both. This duality makes Goa special.</p>
<p>Whether you are looking for a party destination or a quiet getaway to explore heritage sites, Goa welcomes you with both.</p>"""
            udaipur_blog_html = """<h3>Udaipur: A City That Feels Like a Dream You Never Want to Wake Up From</h3>
<br>
<p>There are cities you visit, and then there are cities that stay with you long after you've left. Udaipur is the second kind. Cradled in the folds of the Aravalli hills, sitting quietly beside lakes that mirror the sky, this city doesn't announce itself — it reveals itself slowly, like something sacred. It is grand without being loud. It is old without feeling tired. And somehow, no matter how many people arrive with their cameras and itineraries, Udaipur never feels like it belongs to tourists. It feels like it belongs to time itself.</p>
<p>To actually understand Udaipur, let's look at it through two lenses: The Udaipur of royalty, heritage, and timeless grace. And the Udaipur of alleys, colours, and everyday magic.</p>
<br>
<h4>Aspect One: The Seat of Royalty — Majestic, Unhurried, Eternal</h4>
<p>There is a particular kind of stillness that exists only in places that have seen too much history to be impressed by the present. Udaipur carries that stillness everywhere.</p>
<p>The City Palace rises above the eastern shore of Lake Pichola like something out of a painting that took three hundred years to finish. It is not just a palace — it is an accumulation. Every Maharana added to it, layer by layer, courtyard by courtyard, and what remains today is a labyrinth of marble corridors, mirrored chambers, and balconies that look out over a city that was built to match them. Standing at the top, watching the lake below catch the afternoon light, you understand why the Mewar kings chose this place. They weren't just building a home. They were building a world.</p>
<p>Then there is Lake Pichola itself. It doesn't behave like a lake. It behaves like the soul of the city — calm on the surface, deeply alive underneath. The Lake Palace floats at its centre like a white dream, impossibly still, seemingly untethered from the earth. And the Jag Mandir, lit softly as evenings fall, sits in the water like it was always meant to be there. There is no noise here. Only reflection.</p>
<p>Monsoon Palace on the hill watches over everything from a distance  quiet, observant, slightly mysterious. You climb to it and the whole city spreads below you, and for a moment you understand what it felt like to be the Maharana. Small, briefly, and also infinite.</p>
<br>
<h4>Aspect Two: The Udaipur That Belongs to Its People</h4>
<p>But Udaipur is not only about grandeur. When the golden hour begins to soften the walls of the old city, something shifts. The palaces recede, and the lanes take over.</p>
<p>The old city of Udaipur is not designed for hurrying. It was made for wandering. Walk without a map and you'll find yourself in tiny streets where women sell clay pots outside doorways painted indigo, where a child is flying a kite from a rooftop, where the smell of saffron tea drifts from a window you can't see. This city has texture. It has grain. You feel it underfoot on the old stone paths, you see it in the faded haveli walls, you hear it in the faint bells of a temple tucked so deep into a lane it seems to belong to another century entirely.</p>
<p>Jagdish Temple stands in the middle of all this, unhurried and ancient. People come and go — barefoot, head bowed — and yet somehow, even in the middle of Udaipur's busiest hours, the temple holds its quiet. There's a warmth in this city's spirituality that feels woven into the architecture itself.</p>
<p>The ghats in the evening are perhaps the most honest Udaipur has to offer. Boatmen call out gently. Families sit with their feet near the water. Old men play cards. And the City Palace reflects on the surface of the lake, shimmering, right there and also somewhere else entirely. It is one of those sights you photograph anyway, knowing perfectly well no photograph will hold it.</p>
<br>
<h4>The Real Udaipur Lives Here</h4>
<p>While the iconic places give Udaipur its fame, its truest self lives in the corners most people walk past.</p>
<ul>
<li><strong>Fateh Sagar Lake</strong> is where Udaipur breathes. Less decorated than Pichola, more personal. People come here in the early mornings to walk, to sit on the promenade and say nothing, to watch the sun climb. There's a quiet confidence to Fateh Sagar — it doesn't need to impress anyone.</li>
<li><strong>Sajjangarh at sunset</strong> is non-negotiable. The Monsoon Palace turns the colour of warm sand as the light dies, and the view from its walls is the kind that rearranges something inside you. The whole city, the lakes, the hills — all of it laid out like a reward.</li>
<li><strong>Bagore ki Haveli</strong> is where Udaipur lets its hair down. The evenings here — folk dance, the clap of ghungroos, the courtyard lit by oil lamps — feel like a love letter to Rajasthani culture. Not performative, not stiff. Just alive.</li>
<li><strong>The lanes around Lal Ghat</strong> are where you eat. Rooftop cafés overlooking the lake, where you order chai and forget to leave. The dal baati churma served in small dhabas. The shops selling miniature paintings where artists work with brushes thinner than an eyelash. These lanes are slow and full and entirely themselves.</li>
<li><strong>Shilpgram</strong> on the outskirts feels like walking into a quieter Rajasthan — crafts, colour, the unhurried rhythm of people making things with their hands. It's not spectacular. It's simply real, and that is enough.</li>
</ul>
<br>
<h4>Where Udaipur Slows Down Even Further</h4>
<p>For a city of this beauty, Udaipur is remarkably good at being still.</p>
<p>In Saheliyon ki Bari, the garden of the maidens, fountains murmur, lotus pools reflect the sky, and the sound of the outside world becomes a distant thing. It was built for leisure and it still succeeds at it completely.</p>
<p>At Ahar Cenotaphs, a little away from the main tourist routes, there is near-silence. Hundreds of cenotaphs rising from the earth, worn and graceful, dedicated to the Maharanas of Mewar. The scale of it is humbling. History presses down gently here, not urgently.</p>
<p>And then, unexpectedly, a rooftop café at dusk, with the lake below and the sound of the city softening into evening — that is where Udaipur gives you its most private self. Nothing grand. Just the light, and the water, and the feeling that you are exactly where you are supposed to be.</p>
<br>
<h4>The Thing About Udaipur</h4>
<p>Udaipur does something unusual to people. It slows them down. Visitors who plan three days find themselves staying five. There is no urgency here, and after a while you realise you've stopped manufacturing urgency too.</p>
<p>It is a city of reflection in both senses — the literal kind, where marble and water hold light together, and the interior kind, where you find yourself thinking more clearly, feeling more quietly, wanting less and noticing more.</p>
<p>Other cities ask something of you. Udaipur simply offers. It offers light and water and age and warmth and the very specific pleasure of a place that has been loved continuously for centuries, and still is.</p>
<p>When you leave — and everyone eventually leaves — you carry it differently from most places. Not as photographs, not even as memories exactly. More like a quality of attention. A slower eye. A willingness to sit beside something beautiful and let it simply be.</p>
<p>Udaipur doesn't let you go. It just teaches you how to be still.</p>
<br>
<p><em>written by Lakshya ahuja</em></p>"""

            kashmir_blog_html = """<h3>Kashmir: A Place So Beautiful, It Feels Like the World Made an Exception</h3>
<br>
<p>There are places you hear about your whole life. Places described in poetry, painted in miniatures, whispered about by people who've been there and never quite recovered. Kashmir is one of those places. And the extraordinary thing is — it lives up to all of it. Every single word that has ever been written about this valley feels earned, not exaggerated. Because Kashmir doesn't perform its beauty. It simply exists in it, quietly, completely, as if it has always known what it is.</p>
<p>It sits cradled between mountains that seem to hold it deliberately, the way you'd cup something fragile in both hands. The Dal Lake catches the sky. The Chinars turn gold in autumn. The snow in winter makes the whole valley go soft and silent. And through all of it, the people of Kashmir carry something in them — a warmth, a resilience, a pride — that becomes the most memorable thing you take home.</p>
<p>To actually understand Kashmir, let's look at it through two lenses — The Kashmir of mountains, stillness, and something almost sacred. And the Kashmir of colours, warmth, and an everyday life that is quietly extraordinary.</p>
<br>
<h4>Aspect One: The Kashmir That Takes Your Breath and Doesn't Give It Back</h4>
<p>There is a moment, usually on the first morning, when Kashmir announces itself. You step outside and the air does something to you — cold and clean and impossibly fresh, carrying the faint scent of pine and something you cannot name but will spend years trying to find again. The mountains are right there. Not distant, not symbolic. Right there, enormous and calm, as if they've been waiting.</p>
<p>The Dal Lake at dawn is not something you experience once and move on from. It pulls you back every morning. Shikaras move through the mist, oarsmen dipping paddles with a quiet rhythm that feels centuries old. Houseboats rest on the water — carved and ornate, each one a floating home with curtained windows and smoke rising gently from small chimneys. There is nowhere else on earth that looks like this. You know it while you're standing there. You know you are somewhere that exists only once.</p>
<p>Gulmarg wears its beauty differently. Here it is grand, open, almost theatrical. The meadows in summer are the colour of something from a dream — green so deep it looks painted. And in winter, buried under snow, Gulmarg becomes a different kind of silence. A vast, padded hush where the only sounds are the wind, the creak of pine branches, and your own breath making small clouds in the cold air. The Apharwat peaks above it all, watching, permanent, unconcerned.</p>
<p>Pahalgam is where Kashmir feels most like a poem. The Lidder River runs through it, cold and clear, stones visible at the bottom, water so transparent you question whether it's real. The Betaab Valley opens up around you and you understand immediately why people who come here find it difficult to describe — because it is not a scene, it is a feeling. A particular stillness combined with a particular aliveness that doesn't have a word for it in most languages.</p>
<p>Sonamarg — the meadow of gold — earns its name every morning when the first light hits the mountains and the whole valley turns amber. The glaciers sit above, ancient and unhurried, and the Thajiwas is close enough to walk to, close enough to put your hand on ice that has been there longer than any city you have ever visited.</p>
<br>
<h4>Aspect Two: The Kashmir That Belongs to Its People</h4>
<p>But Kashmir is not only its landscapes. It is, above everything else, its people.</p>
<p>There is a hospitality in Kashmir that does not feel like hospitality in the formal sense — it feels like instinct. Strangers invite you in for kehwa, that amber-coloured Kashmiri tea spiced with cardamom and saffron, served in small cups with walnuts on the side. They don't ask much in return. They just pour. And somehow, sitting there in a wooden house with a kangri warming the room, you feel more at home than you have any right to feel in a place you've only just arrived.</p>
<p>The old city of Srinagar is where you learn who Kashmir really is. It is dense and layered — mosques and shrines tucked into neighbourhoods, wooden architecture that has been standing for hundreds of years, the smell of Kashmiri wazwan drifting from lanes so narrow two people cannot walk side by side. The Hazratbal Shrine on the banks of the Dal holds a particular reverence — not just in the people who come to pray, but in the atmosphere itself. Something in the air around it is different. Quieter. More intentional.</p>
<p>The floating gardens on the Dal are a particular kind of genius. Vegetables grown on beds woven from aquatic plants, tended by farmers in shikaras, harvested and brought to market on the same water they grew on. There is a practicality to it that is also somehow poetic — a whole system of living built around a lake, adapted to it, inseparable from it.</p>
<p>And the wazwan. A meal in Kashmir is not a meal. It is an occasion, a declaration, an act of love. Rogan josh slow-cooked until the meat gives way without being asked. Yakhni, pale and fragrant, perfumed with fennel and yoghurt. Haak — the simple Kashmiri greens — served alongside everything, unpretentious, perfect. To eat a proper wazwan in Kashmir is to understand that some cultures express their whole soul through what they put on a plate.</p>
<br>
<h4>The Real Kashmir Lives Here</h4>
<p>While the famous sights give Kashmir its name, its truest heart lives in the quieter, unhurried places that don't make every itinerary.</p>
<p>The Srinagar Boulevard at dusk is where the city exhales. The lake on one side, the Chinar trees overhead, families walking slowly, vendors selling phirni in small clay pots. There is no urgency here. Just evening, doing what evenings do.</p>
<p>Nishat Bagh and Shalimar Bagh are Mughal gardens that feel less like historical monuments and more like personal letters. Someone built these for someone they loved, with terraced lawns and water channels and roses planted in careful symmetry. You walk through them and feel that old love still somehow present, still somehow warm.</p>
<p>The wooden mosques of the old city — the Shah-i-Hamdan, the Jamia Masjid with its courtyard and its wooden columns — carry an architecture that is entirely Kashmiri, found nowhere else. The craftsmanship in the carved wood speaks of a tradition that has been passed down through hands for generations. It is art that is also faith, built by people who made no distinction between the two.</p>
<p>The papier-mâché shops on Residency Road are where you lose an hour without noticing. Artisans painting boxes and vases with brushes the width of a single hair, working on designs their grandfathers taught them, quiet and focused and extraordinary. You buy something. You know it is not enough to contain what you're feeling, but you buy it anyway.</p>
<p>The meadows of Yusmarg, less visited, less discussed, entirely worth it — are where Kashmir feels most private. Like it is sharing something with you that it doesn't share with everyone.</p>
<br>
<h4>Where Kashmir Slows Down Even Further</h4>
<p>Pari Mahal, the ruined garden palace above Srinagar, looks out over the entire Dal Lake at twilight. The arches frame the view like a painting someone framed and forgot to title. You sit there as the lights of the houseboats begin to appear on the water below, one by one, and the mountains darken, and the sky does things you don't have vocabulary for.</p>
<p>At Shankaracharya Temple, perched high on a hill above the city, everything quiets. Not just the noise — something inside you quiets too. The view from the top makes the city look small and the mountains look endless, which is, of course, exactly right.</p>
<p>And early morning, before anyone is up, standing on the banks of the Dal as the mist clears — that is Kashmir at its most honest. No performance. Just the water, and the mountains, and the light arriving slowly, and the feeling that you are witnessing something that has nothing to do with tourism and everything to do with the world simply being itself.</p>
<br>
<h4>The Thing About Kashmir</h4>
<p>Kashmir does something to the people who visit that is difficult to explain without sounding sentimental. It changes your relationship with stillness. In most places, stillness is the absence of noise. In Kashmir, stillness is a presence. It is full and warm and it asks nothing of you except that you pay attention.</p>
<p>People come here carrying their usual speed — their plans, their schedules, their need to have seen all the things. And Kashmir doesn't argue with any of that. It simply offers something better. A shikara ride that takes longer than expected. A cup of kehwa that you didn't plan to sit down for. A sunset that makes you forget what you were doing before you looked up.</p>
<p>This valley has held beauty through every kind of difficulty. It has persisted, adapted, remained. And the people in it carry that persistence in the same quiet way the mountains carry snow — without complaint, without announcement, simply and completely.</p>
<p>When you leave Kashmir — and everyone eventually leaves — you take the mountains with you in a way that is entirely internal. They appear at odd moments. In a crowded metro, in a noisy office, in the middle of an ordinary Tuesday, something will remind you of that air, that cold, that particular blue of the Himalayan sky at high altitude. And for a moment everything else will feel slightly less real by comparison.</p>
<p>Kashmir doesn't let go. But more than that — you realise you don't want it to. Because to carry Kashmir is to carry proof that somewhere, the world is still that beautiful.</p>
<p>And it is. It genuinely, stubbornly, miraculously is.</p>
<br>
<p><em>written by Lakshya ahuja</em></p>"""

            hyderabad_blog_html = """<h3>Hyderabad: A City of Two Worlds — Where Heritage Meets High-Tech</h3>
<br>
<p>The city of Hyderabad has two different faces that it shows without any problem. On one side, it stands as a modern hub of technology and innovation; on the other, it preserves a rich legacy of culture, history, and cuisine. These two worlds offer perspectives on Hyderabad; On one hand, it is a center for modern technology and innovation, but on the other hand, it has preserved a legacy of culture, history, and food which has helped define Hyderabad. A city built on heritage, cuisine, and community. Together, they make for an urban experience that is rich and deeply layered.</p>
<br>
<h4>Aspect One: The Tech-Driven Metropolis</h4>
<p>It’s been a gradual leap, but Hyderabad now exists in the forefront as a land of IT and business. This rise of HITEC City has put the city on a global map attracting multi-national companies as well as startups and young professionals (ibid). This side of the city is characterized by modern infrastructure, co-working spaces, and corporate parks. There is also a side of the city where historical landmarks such as Golconda Fort and the Charminar still stand as a reminder of the city’s cultural and historical roots.</p>
<p>In this regard, Hyderabad is:</p>
<ul>
<li>Fast-paced and opportunity-driven</li>
<li>Globally networked</li>
<li>Growth-oriented and focused on innovation</li>
</ul>
<br>
<h4>Aspect Two: The Cultural & Culinary Soul</h4>
<p>Outside of its corporate skyline, Hyderabad shows a cultural and indulgent side. It’s a city that has a lot to do with food, customs and unhurried, communal nights.</p>
<p>Legendary dishes include:</p>
<ul>
<li><strong>Hyderabadi Biryani</strong> — is a distinctive, complex, and internationally popular dish.</li>
<li><strong>Haleem</strong> — a dish enjoyed immensely during Ramadan.</li>
<li><strong>Irani Chai</strong> – the constant companion of mundane and great talks alike.</li>
</ul>
<p>Hussain Sagar Lake and other public spaces serve as hubs where masses picnic, converse, and unwind in the open.</p>
<p>Hyderabad in this sense is:</p>
<ul>
<li>For laid back evenings and cultural matters</li>
<li>Strongly traditional</li>
<li>Rich in flavor and sentiment</li>
</ul>
<br>
<h4>Hidden Food Spots in Hyderabad (Local Favorites):</h4>
<p>Recommended spots for a true culinary adventure in Hyderabad:</p>
<ul>
<li><strong>Shah Ghouse (Tolichowki):</strong> A place to go for biryani lovers as this place serves authentic biryanis even during the late nights.</li>
<li><strong>Shadab Hotel (Old City):</strong> Specializing in Mughlai cuisine near Charminar.</li>
<li><strong>Nimrah Café & Bakery:</strong> Best for a cup of chai with a heritage view.</li>
<li><strong>DLF Street Food (Gachibowli):</strong> A popular late-night food street for students and professionals.</li>
</ul>
<p>It is true that these spots represent the pulse of the city in everyday life.</p>
<br>
<h4>Where the City Slows Down: Lakes, Heritage & Cafés</h4>
<p>Amid the rush, Hyderabad has places to relax. Evenings by Hussain Sagar Lake offer serenity, and trips to Golconda Fort provide a silent retreat into historical surroundings. However, the café culture is also being seen with the appearance of Roastery Coffee House, The Gallery Café, and Autumn Leaf Café. These cafés are the hub for the creative and the social for the younger lot.</p>
<br>
<h4>Conclusion: One City, Two Realities</h4>
<p>It is in this contrast that Hyderabad lives and flourishes. It is both driven and relaxed, modern yet deeply rooted. That’s the kind of place Hyderabad is: where success can be chased during the day, and where one can slow down and savor life at night. Hyderabad doesn’t choose between its two identities.. it is both.</p>
<br>
<p><em>written by Siya</em></p>"""

            kanpur_blog_html = """<h3>Kanpur: The City That Doesn't Ask to Be Loved — And Gets Loved Anyway</h3>
<br>
<p>There are cities that announce themselves grandly. Cities with skylines and slogans and carefully curated identities packaged for visitors. And then there are cities like Kanpur — cities that never asked to be on anyone's list, never dressed up for the occasion, never learned the language of tourism. Kanpur is that second kind. Loud, unpolished, relentlessly itself. And somewhere in that honesty, unexpectedly, beautifully — it gets you.</p>
<p>It is not a city of monuments or meadows. It doesn't have a lake that mirrors the sky or a palace that floats on water. What it has is something harder to photograph and easier to feel — a pulse. A particular, stubborn, working-class energy that runs through every street and every person like current through a wire. Kanpur doesn't slow down for anyone. It doesn't soften its edges or lower its volume. It simply is — completely, unapologetically, in every direction at once.</p>
<p>This is not the city you visit to be impressed. It is the city you visit to feel something real.</p>
<p>To actually understand Kanpur, let's look at it through two lenses — <strong>The Kanpur of grit, history, and industrial pride.</strong> And <strong>the Kanpur of food, chaos, and a warmth that catches you completely off guard.</strong></p>
<br>
<h4>Aspect One: The Kanpur That Built Things — And Still Does</h4>
<p>Kanpur carries its history differently from most Indian cities. There are no Mughal domes here, no royal cenotaphs catching the evening light. The history of Kanpur is written in leather and cotton, in factory walls and railway lines, in the sweat of a city that was once the industrial backbone of an entire country.</p>
<p>At its peak, Kanpur was one of the largest industrial cities in Asia. The tanneries of Jajmau, the textile mills, the cotton factories — they made this city matter on maps that had nothing to do with beauty. People came here not to see things but to make things. And that making-culture, that roll-up-your-sleeves, get-it-done spirit — it never left. You feel it everywhere. In the pace of the streets, in the no-nonsense directness of the people, in the way the city moves like it always has somewhere to be.</p>
<p><strong>Jajmau</strong>, one of the oldest continuously inhabited settlements in India, carries a weight of history that sits quietly beneath the industrial noise. Archaeologists have found evidence of settlement here going back thousands of years — this ground has been lived on, worked on, built on for longer than most cities have existed. Walking near it, you feel that age in the air. Kanpur looks industrial on the surface but it is ancient underneath.</p>
<p><strong>Allen Forest Zoo</strong> — locals simply call it the zoo, and it is one of those places that belongs completely to the city. Families arrive in numbers on Sunday mornings, children pulling parents toward the enclosures, old men sitting on benches in no particular hurry. It is not spectacular. It is familiar. And there is a specific kind of happiness that lives only in familiar places, and Kanpur has understood this for generations.</p>
<p><strong>Phool Bagh</strong> and <strong>Ganesh Shankar Vidyarthi Udyan</strong> are the city's breathing spaces — where morning walkers circle the paths, where retired men argue about cricket with genuine urgency, where the city briefly forgets its noise and sits down. These parks are not manicured or cinematic. They are honest, well-used, and quietly loved.</p>
<p>And then there is the <strong>Ganga</strong>. The river at Kanpur is not the postcard Ganga of Varanasi with its ghats and diyas and evening aarti choreographed for a thousand cameras. Here the river is wider, more private, less curated. At <strong>Bithoor</strong>, upstream from the city, the Ganga regains something it loses in crowds — a stillness, a patience, a sense of being something far older than any city built beside it. Bithoor has its own significance — this is where Valmiki is said to have composed the Ramayana, where Nana Sahib fought, where history pressed down quietly into the soil. Walking the ghats here, in the early morning, with the mist still on the water, Kanpur reveals a self that most people never think to look for.</p>
<br>
<h4>Aspect Two: The Kanpur That Belongs to Its Streets</h4>
<p>But Kanpur's real identity — the one that lives in its people — is found not in parks or rivers but in its streets. And on its streets, Kanpur is magnificent.</p>
<p>This is a city that takes food seriously in the way only unselfconscious cities do. There is no performance here, no Instagram lighting, no menu with a backstory. There is just the food, the heat of the tawa, and the understanding that something made well needs no introduction.</p>
<p><strong>Thaggu ke Laddu</strong> is perhaps the most Kanpur thing in existence. The shop has been making one thing for decades, it has the most audaciously self-deprecating name in all of Indian commerce — <em>thaggu</em> meaning swindler — and it is always, always crowded. The laddus are extraordinary. But more than the laddus, it is the confidence of the whole enterprise that is remarkable. No diversification, no rebranding, no expansion. Just one thing, done perfectly, sold honestly, for years without apology. Kanpur in a laddu.</p>
<p><strong>Nazirabad ki Biryani</strong>, the kebabs of <strong>Sisamau</strong>, the <em>poori-sabzi</em> at roadside dhabas that have been occupying the same corner for thirty years — food in Kanpur is not an event, it is a constant. The city eats the way it does everything else: without ceremony, with total commitment.</p>
<p><strong>Birhana Road</strong> in the evening is where Kanpur becomes itself most fully. Shops spilling onto pavements, vendors calling out, the smell of food mixing with the smell of leather goods and seasonal fruit. It is overwhelming and warm and entirely alive. You don't shop on Birhana Road so much as participate in it — carried along by its rhythm, making decisions by instinct, coming away with more than you planned to buy and no regret about any of it.</p>
<p>The <strong>Naveen Market</strong> area carries a similar energy — practical, purposeful, buzzing in that very particular North Indian bazaar way where ten people are speaking simultaneously and everything is somehow moving forward anyway. There is a skill to navigating these places that Kanpur people are born with and visitors acquire slowly, and the acquiring of it feels like a small initiation.</p>
<br>
<h4>The Real Kanpur Lives Here</h4>
<p>The city's truest self lives in the pockets and corners that reward the unhurried visitor.</p>
<p><strong>Bithoor</strong> deserves more time than most people give it. The small ghats, the temples, the narrow lanes leading down to the river — it feels like a different era, tucked into the edge of a modern city without apology. Sit at the ghat in the evening. Watch the river do what rivers do. Let the silence be surprising.</p>
<p><strong>The IIT Kanpur campus</strong> is a small world unto itself — green and wide and strangely peaceful, with a quality of light that feels different from the city around it. The campus has a quietness that Kanpur's streets don't offer, and spending an afternoon there feels like finding a room in a loud house where you can finally hear yourself think.</p>
<p><strong>Massacre Ghat</strong>, with all the weight its name carries, is a reminder that Kanpur played a role in 1857 that history books mention but the city itself carries in its bones. Standing there, beside the river, the ghat quiet and unremarkable-looking, you feel the pressure of what happened here. It is not a comfortable feeling. But it is an honest one. Kanpur does not aestheticize its history. It holds it plainly.</p>
<p><strong>The leather markets</strong> of the city are unlike anything else you'll encounter. Kanpur produces a significant portion of India's leather goods — shoes, bags, belts — and the wholesale markets where this trade happens have a particular energy: professional, loud, entirely unbothered by spectators. Walking through them, you understand where Kanpur's pride comes from. This city made things. It still does.</p>
<br>
<h4>Where Kanpur Slows Down</h4>
<p>For a city this relentless, Kanpur knows — occasionally, reluctantly — how to pause.</p>
<p>On <strong>the Ganga ghats at dawn</strong>, before the city wakes fully, there is a specific peace. The water is grey-gold, the far bank is a dark line, and the city behind you is still gathering itself. In that hour, Kanpur is gentle. Not always, not easily — but genuinely.</p>
<p>In the <strong>old residential mohallas</strong> — Shyam Nagar, Civil Lines, the tree-lined stretches where older bungalows still stand — there is a pace that the main roads don't have. Children cycle home from school. Someone waters plants outside a gate. A tea stall operates without urgency. These pockets remind you that beneath the industrial noise, Kanpur is also just a place where people have been living their ordinary lives for a very long time, and that ordinary life has its own quiet dignity.</p>
<p>And at <strong>Kanpur's evening dhabas</strong>, the ones without names on their boards, where the plastic chairs are mismatched and the dal is perfect — time slows in the best possible way. You sit. You eat. You listen to conversations in the particular Kanpuriya accent that rolls and crackles like something on a low flame. And for a while, the world is just this. This table, this food, this noise that has somehow, somewhere along the way, started to sound like comfort.</p>
<br>
<h4>The Thing About Kanpur</h4>
<p>Kanpur will not charm you immediately. It will not try to. It will meet you at its own pace, on its own terms, with its collar loose and its sleeves rolled up, and it will not apologize for any of it.</p>
<p>But spend a little time here. Walk the streets without an agenda. Eat the food. Sit beside the river. Talk to people who will talk to you with a directness that feels almost startling after cities trained in the art of being pleasant. And slowly, without ceremony, something shifts.</p>
<p>You begin to respect it. And then, quietly, more than you expected — you begin to love it.</p>
<p>Because Kanpur is the kind of city that doesn't perform for you. And there is a profound, rare honesty in that. In a world full of places that have learned to present themselves, Kanpur simply shows up. Every day. The same way it always has — loud and working and warm, carrying its history without drama, feeding its people without fuss, existing without apology.</p>
<p>When you leave, you don't leave with photographs that look good on a screen. You leave with something less photogenic and more lasting — the feeling of a city that was exactly what it was, and somehow, that was exactly enough.</p>
<p>Kanpur doesn't pretend to be anyone's favourite. It just stays with you anyway.</p>
<br>
<p><em>written by Aarna</em></p>"""

            initial_blogs = [
                ('DELHI', 'The Heart of India', 'assets/delhi_city_view.png', 'dual-perspective', delhi_blog_html),
                ('MUMBAI', 'City of Dreams', 'assets/mumbai.jpg', 'dual-perspective', mumbai_blog_html),
                ('GOA', 'Beaches & Beyond', 'assets/goa.jpg', 'dual-perspective', goa_blog_html),
                ('SURAT', 'The Shimmer of Contrast', 'assets/surat.jpg', 'dual-perspective', surat_blog_html),
                ('UDAIPUR', 'The City of Lakes', 'assets/udaipur.png', 'dual-perspective', udaipur_blog_html),
                ('KANPUR', 'The Leather City', 'assets/kanpur.png', 'dual-perspective', kanpur_blog_html),
                ('HYDERABAD', 'Pearls & Technology', 'assets/hyderabad.png', 'dual-perspective', hyderabad_blog_html),
                ('KASHMIR', 'Paradise on Earth', 'assets/kashmir.png', 'dual-perspective', kashmir_blog_html),
                ('AHMEDABAD', 'Heritage & Innovation', 'assets/ahmedabad.png', 'dual-perspective', ahmedabad_blog_html)
            ]
            cursor.executemany(
                "INSERT INTO blogs (name, tagline, image, category, intro_text) VALUES (?, ?, ?, ?, ?)",
                initial_blogs
            )
        
        db.commit()
        db.close()

# Initialize the database
init_db()

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/dashboard')
def dashboard():
    return send_from_directory(app.static_folder, 'dashboard.html')

@app.route('/<path:path>')
def static_proxy(path):
    return send_from_directory(app.static_folder, path)

@app.route('/api/blogs', methods=['GET'])
def get_blogs():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM blogs")
    blogs = [dict(row) for row in cursor.fetchall()]
    db.close()
    return jsonify(blogs)

@app.route('/api/blogs/<int:blog_id>', methods=['GET'])
def get_blog(blog_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM blogs WHERE id = ?", (blog_id,))
    blog = cursor.fetchone()
    db.close()
    if blog:
        return jsonify(dict(blog))
    return jsonify({"error": "Blog not found"}), 404

@app.route('/api/blogs/<int:blog_id>/view', methods=['POST'])
def increment_view(blog_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("UPDATE blogs SET views = views + 1 WHERE id = ?", (blog_id,))
    db.commit()
    db.close()
    return jsonify({"message": "View count incremented"})

@app.route('/api/blogs/<int:blog_id>/comments', methods=['GET'])
def get_comments(blog_id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM comments WHERE blog_id = ? ORDER BY timestamp DESC", (blog_id,))
    comments = [dict(row) for row in cursor.fetchall()]
    db.close()
    return jsonify(comments)

@app.route('/api/blogs/<int:blog_id>/comments', methods=['POST'])
def add_comment(blog_id):
    data = request.json
    author = data.get('author')
    text = data.get('text')
    db = get_db()
    cursor = db.cursor()
    cursor.execute("INSERT INTO comments (blog_id, author, text) VALUES (?, ?, ?)", (blog_id, author, text))
    db.commit()
    new_id = cursor.lastrowid
    db.close()
    return jsonify({"id": new_id, "message": "Comment added"})

@app.route('/api/analytics', methods=['GET'])
def get_analytics():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT name, views FROM blogs ORDER BY views DESC")
    rows = cursor.fetchall()
    db.close()
    
    blog_views = [dict(row) for row in rows]
    total_views = sum(row['views'] for row in blog_views)
    return jsonify({"totalViews": total_views, "blogViews": blog_views})

if __name__ == '__main__':
    app.run(port=3000, debug=True)
