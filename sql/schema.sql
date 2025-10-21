CREATE TABLE "sports" (
  "id" int PRIMARY KEY,
  "name" varchar(255),
  "gender" char(1),
  "venue" varchar(10)
);

-- Has foregin key reference to sports and exercises table 
  -- (sport -> sports ("id"))
  -- (exercise -> exercises ("id"))
CREATE TABLE "sport_exercises" (
  "sport" int,
  "exercise" int,
  PRIMARY KEY ("sport", "exercise")
);

CREATE TABLE "exercises" (
  "id" int PRIMARY KEY,
  "alter_id" varchar,
  "name" varchar,
  "force" varchar,
  "level" varchar,
  "mechanic" varchar,
  "equipment" varchar,
  "category" varchar
);

-- Has foreign key refrenece to exercises (exercise_id -> exercises ("id"))
CREATE TABLE "exercise_instructions" (
  "id" int PRIMARY KEY,
  "exercise_id" int,
  "instruction_number" int,
  "instruction" text NOT NULL
);


-- Has foreign key refrenece to exercises (exercise_id -> exercises ("id"))
CREATE TABLE "exercise_primary_muscles" (
  "id" int PRIMARY KEY,
  "exercise_id" int,
  "muscle" varchar NOT NULL
);

-- Has foreign key reference to exercises (exercise_id -> exercises ("id"))
CREATE TABLE "exercise_secondary_muscles" (
  "id" int PRIMARY KEY,
  "exercise_id" int,
  "muscle" varchar NOT NULL
);

-- Has foreign key reference to exercises (exercise_id -> exercises ("id"))
CREATE TABLE "exercise_images" (
  "id" int PRIMARY KEY,
  "exercise_id" int,
  "image_path" varchar
);

-- Has foreign key reference to sports (sport -> sports ("id"))
CREATE TABLE "teams" (
  "id" int PRIMARY KEY,
  "name" varchar(255),
  "sport" int
);

-- Has foreign key reference to teams (winner_team -> teams ("id"))
CREATE TABLE "championships" (
  "id" int PRIMARY KEY,
  "name" varchar(255),
  "winner_team" int,
  "winner_year" int
);

-- Has foreign key reference to teams (fk_team -> teams ("id"))
-- Has foreign key reference to athletes (fk_athlete -> athletes ("id"))
CREATE TABLE "practices" (
  "fk_team" int,
  "fk_athlete" int,
  "season" VARCHAR(50),
  PRIMARY KEY ("fk_team", "fk_athlete")
);


CREATE TABLE "athletes" (
  "id" int PRIMARY KEY,
  "name" varchar(255),
  "age" int,
  "gender" char(1),
  "height" decimal(5,2),
  "weight" decimal(5,2)
);

CREATE TABLE "users" (
  "id" int SERIAL PRIMARY KEY,
  "username" varchar(255) NOT NULL,
  "password" varchar(255) NOT NULL,
  "first_name" varchar(255),
  "last_name" varchar(255),
  "email" varchar(255)
);

-- Foreign key References (sport_exercises)
ALTER TABLE "sport_exercises" ADD FOREIGN KEY ("sport") REFERENCES "sports" ("id") ON DELETE CASCADE;

ALTER TABLE "sport_exercises" ADD FOREIGN KEY ("exercise") REFERENCES "exercises" ("id") ON DELETE CASCADE;

-- Foreign key References (exercise_instructions, exercise_secondary_muscles, exercise_primary_muscles, exercise_images)
ALTER TABLE "exercise_instructions" ADD FOREIGN KEY ("exercise_id") REFERENCES "exercises" ("id") ON DELETE CASCADE;

ALTER TABLE "exercise_secondary_muscles" ADD FOREIGN KEY ("exercise_id") REFERENCES "exercises" ("id") ON DELETE CASCADE;

ALTER TABLE "exercise_primary_muscles" ADD FOREIGN KEY ("exercise_id") REFERENCES "exercises" ("id") ON DELETE CASCADE;

ALTER TABLE "exercise_images" ADD FOREIGN KEY ("exercise_id") REFERENCES "exercises" ("id") ON DELETE CASCADE;

-- Foreign key References (teams, championships, practices)
ALTER TABLE "teams" ADD FOREIGN KEY ("sport") REFERENCES "sports" ("id") ON DELETE CASCADE;

ALTER TABLE "championships" ADD FOREIGN KEY ("winner_team") REFERENCES "teams" ("id") ON DELETE CASCADE;

ALTER TABLE "practices" ADD FOREIGN KEY ("fk_team") REFERENCES "teams" ("id") ON DELETE CASCADE;

ALTER TABLE "practices" ADD FOREIGN KEY ("fk_athlete") REFERENCES "athletes" ("id") ON DELETE CASCADE;