
class Resolution:
    DAILY  = 'daily'
    HOUR   = 'hour'
    MINUTE = 'minute'

class OptionRight:
    CALL = 'call'
    PUT  = 'put'

class OrderStatus:
    FILLED     = 'filled'
    SUBMITTED  = 'submitted'
    INVALID    = 'invalid'

class OrderDirection:
    SELL = 'sell'
    BUY  = 'buy'

class DayOfWeek:
    MONDAY    = 0
    TUESDAY   = 1
    WEDNESDAY = 2
    THURSDAY  = 3
    FRIDAY    = 4

__all__ = [
    'Resolution', 'OptionRight', 'OrderStatus',
    'OrderDirection', 'DayOfWeek',
]
