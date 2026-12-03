import asyncio
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "backend"))

from sqlalchemy import select, func
from app.db.session import AsyncSessionLocal
from app.models.loyalty import PointTransaction
from app.models.user import User
from app.services.loyalty_service import LoyaltyService

async def repair_duplicate_loyalty_points():
    """Audit and fix duplicate loyalty point transactions and adjust user balances/tiers."""
    async with AsyncSessionLocal() as db:
        print("[AUDIT] Auditing LoyaltyPoint transactions for duplicate awards...")

        # Find reservation_ids with multiple positive earned point transactions
        stmt = (
            select(
                PointTransaction.reservation_id,
                PointTransaction.user_id,
                func.count(PointTransaction.id).label("tx_count"),
            )
            .where(
                PointTransaction.reservation_id.isnot(None),
                PointTransaction.points > 0,
            )
            .group_by(PointTransaction.reservation_id, PointTransaction.user_id)
            .having(func.count(PointTransaction.id) > 1)
        )

        result = await db.execute(stmt)
        duplicates = result.all()

        if not duplicates:
            print("[SUCCESS] No duplicate loyalty point transactions found. Database is clean!")
            return

        print(f"[WARNING] Found {len(duplicates)} reservation(s) with duplicate point transactions.")

        fixed_users_count = 0
        total_deducted_points = 0

        for reservation_id, user_id, count in duplicates:
            # Fetch all earned transactions for this reservation
            tx_res = await db.execute(
                select(PointTransaction)
                .where(
                    PointTransaction.reservation_id == reservation_id,
                    PointTransaction.user_id == user_id,
                    PointTransaction.points > 0,
                )
                .order_by(PointTransaction.id.asc())
            )
            txs = tx_res.scalars().all()

            if len(txs) <= 1:
                continue

            # Keep the first transaction, remove duplicates
            original_tx = txs[0]
            duplicate_txs = txs[1:]

            excess_points = sum(tx.points for tx in duplicate_txs)

            for dup in duplicate_txs:
                await db.delete(dup)

            # Deduct excess points from User
            user_res = await db.execute(select(User).where(User.id == user_id))
            user = user_res.scalar_one_or_none()

            if user:
                user.loyalty_points = max(0, (user.loyalty_points or 0) - excess_points)
                user.loyalty_tier = LoyaltyService.calculate_tier(user.loyalty_points)
                db.add(user)
                fixed_users_count += 1
                total_deducted_points += excess_points
                print(f"  - User #{user_id} (Res #{reservation_id}): Deducted {excess_points} excess points. New balance: {user.loyalty_points} ({user.loyalty_tier})")

        await db.commit()
        print(f"[COMPLETE] Successfully repaired {len(duplicates)} reservations across {fixed_users_count} users! Deducted {total_deducted_points} points.")

if __name__ == "__main__":
    asyncio.run(repair_duplicate_loyalty_points())
