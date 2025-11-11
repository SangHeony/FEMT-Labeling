from django.shortcuts import render

# Create your views here.
from django.contrib.auth import login
from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import CreateView
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm
from django.contrib import messages
from .models import AudioItem, Annotation

from django.conf import settings
from .utils import build_public_audio_url

import logging
import random

logger = logging.getLogger(__name__)

class SignUpView(CreateView):
    template_name = "accounts/signup.html"
    form_class = SignUpForm
    success_url = reverse_lazy("accounts:workspace")

    def form_valid(self, form):
        response = super().form_valid(form)   # self.object 자동 생성
        login(self.request, self.object)
        return response


@login_required
def workspace(request):
    if request.method == "POST":
        audio_id = request.POST.get("audio_id")
        feel = request.POST.get("feel")
        five_element = request.POST.get("five_element")

        # validation check
        if not audio_id:
            messages.error(request, "audio id 확인")
            return redirect("accounts:workspace")
        
        audio = get_object_or_404(AudioItem, id=audio_id)
        
        if not(five_element and feel) : 
            messages.error(request, "라벨링이 되지 않았습니다. 두 항목 모두 체크해주세요!")
            return redirect("accounts:workspace")

        if five_element not in dict(Annotation.FIVE_ELEMENTS):
            messages.error(request, "올바르지 않은 오행 라벨입니다.")
            return redirect("accounts:workspace")

        if feel not in dict(Annotation.FEELS):
            messages.error(request, "올바르지 않은 느낌 라벨입니다.")
            return redirect("accounts:workspace")
        
        obj, created = Annotation.objects.update_or_create(
            user=request.user, 
            audio=audio,
            defaults={
                "five_element": five_element,
                "feel": feel,
                "is_labeled": True,
                "is_played": True
            }
        )
        messages.success(request, "라벨이 저장되었습니다." if created else "라벨이 업데이트되었습니다.")
        return redirect("accounts:workspace")
    


    # 2️⃣ 전체 개수 & 라벨링 완료 개수 계산
    total_count = AudioItem.objects.count()
    # 현재 사용자가 이미 라벨링한 오디오 ID 목록
    labeled_audio_ids = Annotation.objects.filter(user=request.user).values_list("audio_id", flat=True)
    labeled_count = len(labeled_audio_ids)


    # 라벨링하지 않은 음원만 필터
    available_audios = AudioItem.objects.exclude(id__in=labeled_audio_ids)
    audio = None
    if available_audios.exists():
        audio = random.choice(list(available_audios))  # 랜덤 1개 선택
    else:
        # 모든 음원을 라벨링 완료한 경우
        messages.info(request, "라벨링할 남은 음원이 없습니다.")
        return render(request, "accounts/workspace.html", {
            "audio": None,
            "audio_url": None,
            "annotation": None,
            "five_element_choices": Annotation.FIVE_ELEMENTS,
            "feel_choices": Annotation.FEELS,
            "total_count": total_count,
            "labeled_count": labeled_count,
        })
    
    audio_url = None
    if audio:
        audio_url = build_public_audio_url(audio.file, settings.S3_PUBLIC_BASE_URL)

    # 사용자 기존 라벨(있으면) 로딩
    annotation = Annotation.objects.filter(user=request.user, audio=audio).first()

    return render(request, "accounts/workspace.html", {
        "audio": audio,
        "audio_url": audio_url,
        "annotation": annotation,
        "five_element_choices": Annotation.FIVE_ELEMENTS,
        "feel_choices": Annotation.FEELS,
        "total_count": total_count,
        "labeled_count": labeled_count,
    })
