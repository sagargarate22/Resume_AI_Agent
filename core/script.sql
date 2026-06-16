-- ======================================================
-- 1. Master Table: Candidate
-- ======================================================
CREATE TABLE candidates (
    candidate_id SERIAL PRIMARY KEY,
    first_name VARCHAR(200),
    last_name VARCHAR(200),
    phone VARCHAR(50),
    email VARCHAR(200),
    professional_summary TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- ======================================================
-- 2. Skills (Many-to-One)
-- ======================================================
CREATE TABLE candidate_skills (
    skill_id SERIAL PRIMARY KEY,
    candidate_id INT REFERENCES candidates(candidate_id) ON DELETE CASCADE,
    skill_name VARCHAR(200) NOT NULL
);

-- ======================================================
-- 3. Education (Many-to-One)
-- ======================================================
CREATE TABLE candidate_education (
    education_id SERIAL PRIMARY KEY,
    candidate_id INT REFERENCES candidates(candidate_id) ON DELETE CASCADE,
    name VARCHAR(300),
    start_year VARCHAR(20),
    end_year VARCHAR(20),
    degree VARCHAR(200)
);

-- ======================================================
-- 4. Projects (Many-to-One)
-- ======================================================
CREATE TABLE candidate_projects (
    project_id SERIAL PRIMARY KEY,
    candidate_id INT REFERENCES candidates(candidate_id) ON DELETE CASCADE,
    name VARCHAR(300),
    start_year VARCHAR(20),
    end_year VARCHAR(20),
    project_details TEXT
);

-- ======================================================
-- 5. Project Tech Stack (Many-to-One)
-- ======================================================
CREATE TABLE project_stack (
    stack_id SERIAL PRIMARY KEY,
    project_id INT REFERENCES candidate_projects(project_id) ON DELETE CASCADE,
    tech_name VARCHAR(200) NOT NULL
);

-- ======================================================
-- 6. Experience (Many-to-One)
-- ======================================================
CREATE TABLE candidate_experience (
    experience_id SERIAL PRIMARY KEY,
    candidate_id INT REFERENCES candidates(candidate_id) ON DELETE CASCADE,
    company_name VARCHAR(300),
    start_year VARCHAR(20),
    end_year VARCHAR(20),
    job_role VARCHAR(200),
    location VARCHAR(200),
    description TEXT
);

-- ======================================================
-- 7. Certification (Many-to-One)
-- ======================================================
CREATE TABLE candidate_certifications (
    certification_id SERIAL PRIMARY KEY,
    candidate_id INT REFERENCES candidates(candidate_id) ON DELETE CASCADE,
    certification_name VARCHAR(300)
);

-- ======================================================
-- 8. Achievements (Many-to-One)
-- ======================================================
CREATE TABLE candidate_achievements (
    achievement_id SERIAL PRIMARY KEY,
    candidate_id INT REFERENCES candidates(candidate_id) ON DELETE CASCADE,
    achievement_text TEXT
);

-- ======================================================
-- 9. Additional Information (Many-to-One)
-- ======================================================
CREATE TABLE candidate_additional_info (
    info_id SERIAL PRIMARY KEY,
    candidate_id INT REFERENCES candidates(candidate_id) ON DELETE CASCADE,
    info_text TEXT Null
);
