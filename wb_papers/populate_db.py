import os
import django

COMMON_STREAMS = [
    'Computer Science & Engineering',
    'Information Technology',
    'Electronics & Communication Engineering',
    'Mechanical Engineering',
    'Civil Engineering',
    'Electrical Engineering',
]
IEM_UEM_EXTRA = [
    'CSE (AI/ML)', 'CSE (IoT)', 'CSE (DS)',
    'Electrical and Electronics Engineering', 'Biotechnology',
]

# (name, university type, extra streams)
COLLEGES = [
    ('Maulana Abul Kalam Azad University of Tech (MAKAUT)', 'MAKAUT', ['CSE (AI/ML)']),
    ('JIS University', 'AUTONOMOUS', []),
    ('Jadavpur University', 'JU', []),
    ('Kalyani Government Engineering College', 'MAKAUT', []),
    ('Heritage Institute of Technology', 'AUTONOMOUS', []),
    ('Institute of Engineering and Management', 'AUTONOMOUS', IEM_UEM_EXTRA),
    ('Techno Main Salt Lake', 'MAKAUT', []),
    ('University of Calcutta', 'CU', []),
    ('Adamas University', 'AUTONOMOUS', []),
    ('Jalpaiguri Government Engineering College', 'MAKAUT', []),
    ('University of Engineering & Management', 'AUTONOMOUS', IEM_UEM_EXTRA),
    ('Techno India University', 'AUTONOMOUS', []),
]


def populate():
    from colleges.models import College, Stream

    for name, university, extra in COLLEGES:
        college, created = College.objects.get_or_create(
            name=name, defaults={'university': university}
        )
        print(f"{'Added' if created else 'Exists'}: {college.name}")

        for stream_name in COMMON_STREAMS + extra:
            Stream.objects.get_or_create(college=college, name=stream_name)


if __name__ == '__main__':
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wb_papers.settings')
    django.setup()
    populate()
    from colleges.models import College, Stream
    print(f"Done. Colleges: {College.objects.count()}, Streams: {Stream.objects.count()}")
