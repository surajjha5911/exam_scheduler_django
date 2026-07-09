from django.shortcuts import render

from .forms import DatasetUploadForm
from .scheduling import DatasetError, generate_schedule, parse_dataset, schedule_summary


SAMPLE_DATASET = """COURSES:
CS101 | 120 | S1, S2, S3, S4
MA101 | 90  | S3, S5, S6
PH101 | 90  | S1, S7, S8
EN101 | 60  | S2, S5

ROOMS:
Hall A | 4
Hall B | 3
Lab 1  | 2
"""


def index(request):
    form = DatasetUploadForm()
    schedule = None
    summary = None
    error = None

    if request.method == "POST":
        form = DatasetUploadForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = form.cleaned_data["dataset"]
            text = uploaded_file.read().decode("utf-8", errors="replace")
            try:
                courses, rooms = parse_dataset(text)
                schedule = generate_schedule(courses, rooms)
                summary = schedule_summary(schedule)
            except DatasetError as exc:
                error = str(exc)

    return render(
        request,
        "scheduler/index.html",
        {
            "form": form,
            "schedule": schedule,
            "summary": summary,
            "error": error,
            "sample_dataset": SAMPLE_DATASET,
        },
    )
