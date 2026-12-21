from django.db import models


class SkillCategory(models.Model):
    title = models.CharField("عنوان دسته", max_length=60)
    order = models.PositiveSmallIntegerField("ترتیب", default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "دسته‌بندی مهارت"
        verbose_name_plural = "دسته‌بندی مهارت‌ها"

    def __str__(self):
        return self.title

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Skill(models.Model):
    category = models.ForeignKey(
        SkillCategory,
        on_delete=models.CASCADE,
        related_name="skills",
        verbose_name="دسته",
    )
    name = models.CharField("نام مهارت", max_length=60)
    icon = models.CharField(
        "متن آیکون", max_length=4, blank=True,
        help_text="مثلاً DJ یا SQL. اگر خالی بماند، از حروف اول نام استفاده می‌شود.",
    )
    level = models.PositiveSmallIntegerField(
        "سطح (۱ تا ۵)", null=True, blank=True,
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )
    show_level = models.BooleanField("ستاره‌ی سطح نمایش داده شود", default=False)
    show_on_home = models.BooleanField("در صفحه‌ی اصلی نمایش داده شود", default=True)
    order = models.PositiveSmallIntegerField("ترتیب", default=0)
    is_active = models.BooleanField("فعال", default=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "مهارت"
        verbose_name_plural = "مهارت‌ها"
        constraints = [
            models.UniqueConstraint(
                fields=["category", "name"], name="unique_skill_per_category"
            )
        ]

    def __str__(self):
        return self.name

    @property
    def icon_text(self):
        return (self.icon or self.name[:2]).upper()

    @property
    def stars(self):
        if not (self.show_level and self.level):
            return ""
        return "★" * self.level + "☆" * (5 - self.level)