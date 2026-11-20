from expense_tracker.models.user import User
from expense_tracker.models.profile import Profile
from expense_tracker.models.category import Category
from expense_tracker.models.expense import Expense
from expense_tracker.models.tags import Tag
from expense_tracker.models.expense_tag import expense_tags
from expense_tracker.models.refresh_token import RefreshToken
# Concept	Purpose
# back_populates	Connects relationship attributes on two models
# uselist=False	Makes a relationship return a single object instead of a collection
# secondary	Specifies the junction table for a Many-to-Many relationship