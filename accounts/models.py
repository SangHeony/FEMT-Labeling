# accounts/models.py
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models
from django.utils import timezone
from django.conf import settings

class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("이메일은 필수 입력 항목입니다.")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        if not password:
            raise ValueError("관리자는 비밀번호가 필요합니다.")
        return self.create_user(email, password, **extra_fields)

class CustomUser(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=50, blank=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(default=timezone.now)

    objects = CustomUserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []  # createsuperuser 시 추가 필드 없음

    def __str__(self):
        return self.email
    

class AudioItem(models.Model):
    
    title = models.CharField(max_length=200)
    file = models.TextField()  # S3 URL 저장
    year = models.IntegerField(default=None)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title

class Annotation(models.Model):
    FIVE_ELEMENTS = [
        ("wood", "목(木)"),
        ("fire", "화(火)"),
        ("earth", "토(土)"),
        ("metal", "금(金)"),
        ("water", "수(水)"),
        ("none", "미선택"),
    ]
    FEELS = [
        ("warm", "따뜻함, 부드러움"),
        ("fabulous", "화려함, 아름다움"),
        ("harmonious", "포용력, 조화로움"),
        ("frosty", "싸늘함, 쓸쓸함"),
        ("dark", "어두움, 차가움"),
        ("none", "미선택"),
    ]

    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    audio = models.ForeignKey(AudioItem, on_delete=models.CASCADE, related_name="annotations")
    five_element = models.CharField(max_length=10, choices=FIVE_ELEMENTS)
    feel = models.CharField(max_length=10, choices=FEELS)
    
    is_labeled = models.BooleanField(default=False)
    is_played = models.BooleanField(default=False)

    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ("user", "audio")  # 같은 사용자가 같은 음원은 1번만 라벨링

    def __str__(self):
        return f"{self.user} - {self.audio} -> {self.is_labeled}"
