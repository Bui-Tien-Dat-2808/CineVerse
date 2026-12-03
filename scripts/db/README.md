# scripts/db — Database Maintenance Scripts

Các script one-off dùng cho maintenance / debug DB. Chạy từ thư mục `backend/`:

```
# Inspect room/seat layout
python scripts/db/inspect_rooms.py

# Repair showtime_seats bị thiếu
python scripts/db/repair_showtime_seats.py

# Update room layouts + enum seattype
python scripts/db/update_rooms.py

# Kiểm tra giá trị enum seattype trong PostgreSQL
python scripts/db/check_enum.py
```

> Lưu ý: Đảm bảo đã kích hoạt venv và đang ở thư mục backend/ trước khi chạy.
> Các script này thay đổi trực tiếp DB — chỉ dùng khi biết rõ tác động.
