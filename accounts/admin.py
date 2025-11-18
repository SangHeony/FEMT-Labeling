from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.translation import gettext_lazy as _
from .models import CustomUser
# from .admin_forms import CustomUserCreationForm, CustomUserChangeForm

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    # admin에서 사용할 폼 지정
    # add_form = CustomUserCreationForm
    # form = CustomUserChangeForm
    model = CustomUser

    # 리스트 화면 (columns)
    list_display = ("email", "name", "is_staff", "is_active", "date_joined")
    list_filter = ("is_staff", "is_superuser", "is_active", "groups")
    search_fields = ("email", "name")
    ordering = ("-date_joined",)

    # 기본 UserAdmin은 username을 전제로 하므로, email 중심으로 fieldsets/ add_fieldsets 재정의
    fieldsets = (
        (_("기본 정보"), {"fields": ("email", "name", "password")}),
        (_("권한"), {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        (_("중요 일자"), {"fields": ("last_login", "date_joined")}),
    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "name", "password1", "password2", "is_active", "is_staff", "is_superuser", "groups", "user_permissions"),
        }),
    )

    readonly_fields = ("last_login", "date_joined")
    list_per_page = 25
    date_hierarchy = "date_joined"



from django.contrib import admin
from .models import AudioItem, Annotation
# (이미 CustomUser Admin 등록이 있다면 아래만 추가)
@admin.register(AudioItem)
class AudioItemAdmin(admin.ModelAdmin):
    list_display = ("title", "file", "created_at")
    search_fields = ("title",)

@admin.register(Annotation)
class AnnotationAdmin(admin.ModelAdmin):
    list_display = ("user", "audio", "is_labeled", "created_at")
    list_filter = ("user__email","five_element", "feel")
    search_fields = ("user__email", "audio__title")