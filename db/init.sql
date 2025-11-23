-- Create messages table
CREATE TABLE IF NOT EXISTS messages (
    id SERIAL PRIMARY KEY,
    text VARCHAR(255) NOT NULL
);

-- Insert initial sample record
INSERT INTO messages (text) VALUES ('Hello, this is the first message!');

