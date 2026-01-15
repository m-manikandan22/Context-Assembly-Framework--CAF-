CREATE TABLE IF NOT EXISTS questions (
    id TEXT PRIMARY KEY,
    category TEXT NOT NULL,
    question_text TEXT NOT NULL,
    input_type TEXT NOT NULL,
    options TEXT, -- JSON array for select/multiselect
    required INTEGER DEFAULT 0,
    conditional_logic TEXT -- JSON object defining dependencies
);

CREATE TABLE IF NOT EXISTS contexts (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    data TEXT NOT NULL, -- JSON blob of the normalized context
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS instructions (
    id TEXT PRIMARY KEY,
    context_id TEXT NOT NULL,
    name TEXT NOT NULL,
    current_version_id INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(context_id) REFERENCES contexts(id)
);

CREATE TABLE IF NOT EXISTS versions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    instruction_id TEXT NOT NULL,
    version_number INTEGER NOT NULL,
    content TEXT NOT NULL,
    change_description TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(instruction_id) REFERENCES instructions(id)
);

CREATE TABLE IF NOT EXISTS variants (
    id TEXT PRIMARY KEY,
    parent_instruction_id TEXT NOT NULL,
    content TEXT NOT NULL,
    variant_type TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(parent_instruction_id) REFERENCES instructions(id)
);

CREATE TABLE IF NOT EXISTS feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    instruction_id TEXT NOT NULL,
    version_id INTEGER,
    rating INTEGER,
    tags TEXT, -- JSON array
    comments TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(instruction_id) REFERENCES instructions(id)
);
