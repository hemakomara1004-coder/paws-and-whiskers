from django.db import models
from user.models import User

#create your models here.

class Adoption(models.Model):
    id = models.AutoField(primary_key=True, name='id')
    animal_name = models.CharField(max_length=150, null=True, blank=True, name='animal_name')
    pet_type = models.CharField(max_length=100, null=True, blank=True, name='pet_type')
    pet_breed = models.CharField(max_length=150, null=True, blank=True, name='pet_breed')
    pet_gender = models.CharField(max_length=10, choices=[('Male', 'Male'), ('Female', 'Female')], null=True, blank=True, name='pet_gender')
    current_owner = models.CharField(max_length=150, name='current_owner')
    current_owner_phone = models.CharField(max_length=15, name='current_owner_phone')
    current_owner_email = models.EmailField(blank=True, name='current_owner_email')
    current_owner_address = models.TextField(name='current_owner_address')
    reason_for_adoption = models.TextField(name='reason_for_adoption')
    adoption_location = models.TextField(name='adoption_location')
    adopting_owner_name = models.CharField(max_length=150, null=True, blank=True, name='adopting_owner_name')
    adopting_owner_phone = models.CharField(max_length=15, null=True, blank=True, name='adopting_owner_phone')
    adopting_owner_email = models.EmailField(null=True, blank=True, name='adopting_owner_email')
    adopting_owner_address = models.TextField(null=True, blank=True, name='adopting_owner_address')
    pet_age_months = models.PositiveIntegerField(name='pet_age_months')
    adoption_date = models.DateField(null=True, blank=True, name='adoption_date')
    status = models.CharField(max_length=50, choices=[('Available', 'Available'), ('Not Available', 'Not Available'), ('Pending', 'Pending')], default='Available', name='status')

    def __str__(self):
        return f"{self.animal_name} - {self.status}"


class AdoptionHealth(models.Model):
    id = models.AutoField(primary_key=True, name='id')
    adoption = models.OneToOneField(Adoption, on_delete=models.CASCADE, name='adoption')
    health_issues = models.TextField(blank=True, name='health_issues')
    allergies = models.TextField(blank=True, name='allergies')
    previous_surgeries = models.TextField(blank=True, name='previous_surgeries')
    current_medicines = models.TextField(blank=True, name='current_medicines')
    vaccination_status = models.CharField(max_length=100, blank=True, name='vaccination_status')
    dietary_requirements = models.TextField(blank=True, name='dietary_requirements')
    behavioural_issues = models.TextField(blank=True, name='behavioural_issues')
    special_care = models.TextField(blank=True, name='special_care')

    def __str__(self):
        return f"Health - {self.adoption.animal_name}"


class AdoptionApplication(models.Model):
    id = models.AutoField(primary_key=True, name='id')
    adoption = models.ForeignKey(Adoption, on_delete=models.CASCADE, name='adoption')
    applicant = models.ForeignKey(User, on_delete=models.CASCADE, name='applicant')
    phone = models.CharField(max_length=15, name='phone')
    address = models.TextField(name='address')
    house_type = models.CharField(max_length=50, name='house_type')
    previous_pet_experience = models.TextField(blank=True, name='previous_pet_experience')
    other_pets_at_home = models.TextField(blank=True, name='other_pets_at_home')
    family_approval = models.BooleanField(default=False, name='family_approval')
    can_provide_medical_care = models.BooleanField(default=False, name='can_provide_medical_care')
    application_date = models.DateTimeField(auto_now_add=True, name='application_date')
    verification_status = models.CharField(max_length=50, default='Pending', name='verification_status')
    home_visit_status = models.CharField(max_length=50, default='Pending', name='home_visit_status')
    meeting_date = models.DateField(null=True, blank=True, name='meeting_date')
    decision_reason = models.TextField(blank=True, name='decision_reason')

    def __str__(self):
        return f"{self.applicant.username} - {self.verification_status}"


class AdoptionDocument(models.Model):
    id = models.AutoField(primary_key=True, name='id')
    adoption = models.ForeignKey(Adoption, on_delete=models.CASCADE, name='adoption')
    document_name = models.CharField(max_length=200, name='document_name')
    document = models.FileField(upload_to='adoption_documents/', name='document')
    uploaded_at = models.DateTimeField(auto_now_add=True, name='uploaded_at')
    is_agreement = models.BooleanField(default=False, name='is_agreement')

    def __str__(self):
        return self.document_name


class AdoptionFollowUp(models.Model):
    id = models.AutoField(primary_key=True, name='id')
    adoption = models.ForeignKey(Adoption, on_delete=models.CASCADE, name='adoption')
    follow_up_date = models.DateField(name='follow_up_date')
    follow_up_type = models.CharField(max_length=100, name='follow_up_type')
    feedback = models.TextField(blank=True, name='feedback')
    pet_status = models.CharField(max_length=100, name='pet_status')
    is_returned = models.BooleanField(default=False, name='is_returned')
    return_reason = models.TextField(blank=True, name='return_reason')

    def __str__(self):
        return f"Follow-up - {self.adoption.animal_name}"