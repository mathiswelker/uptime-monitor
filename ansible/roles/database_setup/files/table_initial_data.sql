TRUNCATE TABLE hosts RESTART IDENTITY CASCADE;

INSERT INTO hosts (name, url)
VALUES
    ('ChatGPT', 'https://chatgpt.com'),
    ('Anthropic Claude', 'https://claude.ai'),
    ('Google Gemini', 'https://gemini.google.com'),
    ('Grok', 'https://grok.com')
ON CONFLICT (url) DO NOTHING;
