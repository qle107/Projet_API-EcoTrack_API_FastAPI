from sqlalchemy import select, func
from app.db.models import Indicator
class CRUDIndicator:
    async def create(self, db, obj_in):
        ind = Indicator(**obj_in)
        db.add(ind)
        await db.commit()
        await db.refresh(ind)
        return ind

    async def get_filtered(self, db, skip: int = 0, limit: int = 100, from_ts=None, to_ts=None, zone_id=None, type=None):
        q = select(Indicator)
        if from_ts:
            q = q.where(Indicator.timestamp >= from_ts)
        if to_ts:
            q = q.where(Indicator.timestamp <= to_ts)
        if zone_id:
            q = q.where(Indicator.zone_id == zone_id)
        if type:
            q = q.where(Indicator.type == type)
        q = q.offset(skip).limit(limit)
        r = await db.execute(q)
        return r.scalars().all()

    async def aggregate_avg(self, db, from_ts, to_ts, zone_id=None, type=None):
        q = select(func.strftime('%Y-%m-%d', Indicator.timestamp).label('period'), func.avg(Indicator.value).label('avg')).where(Indicator.timestamp >= from_ts).where(Indicator.timestamp <= to_ts)
        if zone_id:
            q = q.where(Indicator.zone_id == zone_id)
        if type:
            q = q.where(Indicator.type == type)
        q = q.group_by('period').order_by('period')
        r = await db.execute(q)
        return r.all()

crud_indicator = CRUDIndicator()