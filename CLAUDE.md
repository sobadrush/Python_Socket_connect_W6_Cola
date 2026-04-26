# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Week 6 - Socket Coordinate Synchronization**: Peer-to-peer multiplayer coordinate synchronization using UDP sockets and Pygame. Two instances of the application communicate real-time player positions and state (e.g., background color) over network.

## Quick Start

### Prerequisites
- Python 3.x with virtual environment activated (`.venv`)
- Dependencies: `pygame` (for graphics), `socket` (built-in), `json` (built-in)

### Running the Application

**Standard (single-player test mode)**:
```bash
python sync_player.py
```
Hardcoded to connect to `127.0.0.1:5000`. Useful for self-testing.

**Production (multiplayer)**:
```bash
python w6_sync_player_complete.py
```
Prompts for partner's IP address at startup. Run two instances with different IPs to test coordination.

### Testing & Learning

**JSON serialization/deserialization**:
```bash
python json_test.py
```
Demonstrates how player data (coordinates, state) is packed/unpacked for network transmission.

**Verification**:
```bash
python test.py
```
Minimal smoke test.

## Architecture

### Network Protocol
- **Transport**: UDP (connectionless, fast, low overhead)
- **Binding**: Both instances bind to `0.0.0.0:5000` (listening on all interfaces, port 5000)
- **Data Format**: JSON-encoded player state
  - Required: `x`, `y` (position coordinates)
  - Optional: `bg` (background color as [R, G, B] array)

### Key Design Patterns

**Non-blocking Socket I/O**:
```python
sock.setblocking(False)
```
Prevents `recvfrom()` from blocking the game loop. Missing packets are silently ignored, allowing smooth 60 FPS updates.

**Game Loop Structure**:
1. Receive opponent data (non-blocking)
2. Handle pygame events (user input, window close)
3. Update player position based on keyboard input
4. Render graphics (player + opponent)
5. Send own state to opponent

**Error Handling**:
- `BlockingIOError`: Expected when no data available → silently continue
- `json.JSONDecodeError`: Malformed packets → silently ignore
- `OSError`: Network errors (brief disconnections) → silently ignore

### State Representation

**Player Package** (sent each frame):
```python
{
  "x": int,          # Horizontal position (pixels)
  "y": int,          # Vertical position (pixels)
  "bg": [R, G, B]    # Background color (optional, only in complete version)
}
```

## File Reference

| File | Purpose |
|------|---------|
| `sync_player.py` | Starter version; TARGET_IP hardcoded to `127.0.0.1` |
| `w6_sync_player_complete.py` | Full version with IP prompt and color synchronization |
| `w6_sync_player_student_*.py` | Student template versions (likely missing implementation) |
| `json_test.py` | JSON serialization exercise |
| `test.py` | Minimal test file |

## Common Development Tasks

### Debugging Network Issues
1. Check IP address is reachable: `ping <target-ip>`
2. Verify both instances are running (one will output: "連線成功！準備將座標同步給 ...")
3. Check socket is non-blocking: `sock.setblocking(False)` should be called
4. Confirm target port (5000) is not in use: `lsof -i :5000`

### Adding New Player State
1. Add field to `my_package` dict before JSON serialization
2. Update receiver to extract field from `enemy_package`
3. Example: adding rotation angle
   ```python
   my_package = {"x": my_x, "y": my_y, "angle": rotation}
   enemy_angle = enemy_package.get('angle', 0)  # Default to 0
   ```

### Testing Locally (Same Machine)
Run two terminal windows with:
```bash
python w6_sync_player_complete.py
# When prompted: enter 127.0.0.1 for Target IP
```
Both instances will relay coordinates to each other on the same machine.

### Graphics Rendering
- Player (self): Blue rectangle `(59, 130, 246)`
- Opponent: Green rectangle `(16, 185, 129)`
- Canvas: 800×600, 60 FPS target
- Position: `(x, y)` is top-left corner of 40×40 square

## Key Concepts

**Serialization** (see `json_test.py`):
- `json.dumps(dict)` → JSON string (for transmission)
- `json.loads(string)` → dict (after reception)

**UDP Sockets**:
- Connectionless: no formal handshake; packets may be lost
- Fast: minimal protocol overhead
- Suitable for real-time games where occasional data loss is acceptable

**Pygame Event Loop**:
- Non-blocking `pygame.event.get()` for input
- Continuous render at `clock.tick(60)` (60 FPS)
- `pygame.KEYDOWN` and `pygame.QUIT` events
- Held key state via `pygame.key.get_pressed()`

## Chinese Comments in Code
Code includes extensive Chinese comments (線上遊戲同步、序列化、非阻塞 socket, etc.). These are intentional for clarity in a mixed-language learning context. Preserve during edits.

## Caveat: Incomplete Student Files
`w6_sync_player_student_*.py` variants likely have missing implementations (e.g., missing serialization, missing receive logic). When extending these, refer to `w6_sync_player_complete.py` as the authoritative reference.
