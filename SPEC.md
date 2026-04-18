# Python Code Puzzle Game - Specification

## 1. Project Overview
- **Project Name**: PyCode Puzzle
- **Type**: HTML5 Educational Game
- **Core Functionality**: A coding puzzle game where players complete Python code snippets by selecting the correct answer from multiple choices
- **Target Users**: Beginner to intermediate Python learners

## 2. UI/UX Specification

### Layout Structure
- **Header**: Game title, level indicator, lives remaining
- **Main Area**: Code display area showing incomplete Python code with blanks
- **Options Area**: 4 answer choices as clickable puzzle pieces
- **Footer**: Score display and progress bar

### Responsive Breakpoints
- Mobile: < 768px (vertical stack layout)
- Desktop: >= 768px (centered card layout)

### Visual Design
- **Color Palette**:
  - Background: #1a1a2e (dark navy)
  - Card Background: #16213e (darker blue)
  - Primary Accent: #0f3460 (deep blue)
  - Success: #00d9ff (cyan)
  - Error: #ff6b6b (coral red)
  - Warning: #ffd93d (yellow)
  - Text Primary: #e8e8e8
  - Text Secondary: #a0a0a0
  - Code Background: #0d1117 (github dark)
  - Code Text: #c9d1d9

- **Typography**:
  - Font Family: 'Fira Code' for code, 'Poppins' for UI
  - Code Size: 16px
  - Heading: 24px
  - Body: 14px

- **Spacing**:
  - Container padding: 24px
  - Element gap: 16px
  - Border radius: 12px

- **Visual Effects**:
  - Subtle glow on hover for options
  - Pulse animation on correct answer
  - Shake animation on wrong answer
  - Progress bar with gradient fill

### Components
- **Code Display**: Syntax highlighted Python code with `_____` as blank placeholders
- **Answer Options**: 4 clickable cards with code snippets
- **Lives Counter**: 3 heart icons
- **Level Indicator**: "Level X/20"
- **Progress Bar**: Visual progress through current level
- **Feedback Modal**: Shows correct/incorrect with explanation

## 3. Functionality Specification

### Core Features

#### Question Types (varies within levels):
1. **Fill Blank**: Complete the missing code segment
2. **Fix Error**: Select the correct fix for broken code
3. **Complete Function**: Choose the correct function body
4. **Predict Output**: Select what the code will output

#### Level Progression (20 Levels):
- **Levels 1-5** (Easy): Basic syntax, variables, print, simple operations
- **Levels 6-10** (Medium): Loops, conditions, lists, functions
- **Levels 11-15** (Hard): Dictionaries, file handling, classes, comprehensions
- **Levels 16-20** (Expert): Advanced concepts, decorators, generators, error handling

#### Question Format Variations:
- Single blank to fill
- Multiple blanks (2-3) in same question
- Code with error to identify
- Code execution result prediction

#### Lives System:
- Start with 3 lives
- Lose 1 life per wrong answer
- Game over at 0 lives → restart from Level 1
- Correct answer = no life lost

#### Progress Saving (Cache):
- Save current level to localStorage
- Save remaining lives to localStorage
- Save total score to localStorage
- Auto-load on page refresh

### User Interactions
1. Click option to select answer
2. Visual feedback on selection (correct/incorrect)
3. Show explanation after each answer
4. "Next" button to proceed after answer
5. "Play Again" button on game over

### Edge Cases
- Handle localStorage unavailable (fallback to session)
- Handle rapid clicking (debounce)
- Shuffle answer positions each time

## 4. Acceptance Criteria

### Visual Checkpoints
- [ ] Dark theme with cyan accents renders correctly
- [ ] Code is syntax highlighted
- [ ] Answer options are clearly distinguishable
- [ ] Animations play smoothly
- [ ] Responsive on mobile devices

### Functional Checkpoints
- [ ] 20 unique levels load correctly
- [ ] Each level has varying question formats
- [ ] Lives decrease on wrong answer
- [ ] Game restarts at Level 1 when lives = 0
- [ ] Progress persists after page refresh
- [ ] Score updates correctly
- [ ] All Python code examples are valid