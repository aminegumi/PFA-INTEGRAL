from django.contrib.auth import get_user_model
from django.core.cache import cache
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase
from .models import Departement, JobCategories, Employee

class HRAccessTests(APITestCase):
    def setUp(self):
        cache.clear()
        User = get_user_model()
        self.password = 'Synthetic-test-password-2026!'
        self.staff = User.objects.create_user(username='staff', email='staff@example.invalid', password=self.password, is_staff=True)
        self.ordinary = User.objects.create_user(username='ordinary', email='ordinary@example.invalid', password=self.password)
        self.token = Token.objects.create(user=self.staff)
        self.ordinary_token = Token.objects.create(user=self.ordinary)

    def test_all_hr_resources_require_staff(self):
        for path in ['employee', 'departement', 'jobCategorie', 'experience', 'academicCurriculum', 'departement/list_department_employees']:
            self.client.credentials()
            self.assertEqual(self.client.get('/api/'+path+'/').status_code, 401)
            self.client.credentials(HTTP_AUTHORIZATION='Token '+self.ordinary_token.key)
            self.assertEqual(self.client.get('/api/'+path+'/').status_code, 403)
            self.client.credentials(HTTP_AUTHORIZATION='Token '+self.token.key)
            self.assertEqual(self.client.get('/api/'+path+'/').status_code, 200)

    def test_registration_cannot_grant_staff_permissions(self):
        response = self.client.post('/api/register/', {'username':'fixture', 'email':'fixture@example.invalid', 'password': self.password, 'is_staff':True}, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertFalse(get_user_model().objects.get(username='fixture').is_staff)
        self.assertNotIn('password',response.data)

    def test_login_logout_and_revocation(self):
        response = self.client.post('/api/login/', {'email':self.staff.email,'password':self.password}, format='json')
        self.assertEqual(response.status_code,200)
        self.client.credentials(HTTP_AUTHORIZATION='Token '+response.data['token'])
        self.assertEqual(self.client.post('/api/logout/').status_code,204)
        self.assertEqual(self.client.get('/api/employee/').status_code,401)

    def test_ordinary_and_inactive_accounts_cannot_login(self):
        for user in [self.ordinary,self.staff]:
            if user == self.staff:
                user.is_active=False
                user.save()
            self.assertEqual(self.client.post('/api/login/', {'email':user.email,'password':self.password}, format='json').status_code,403)

    def test_staff_can_create_department_and_employee(self):
        self.client.credentials(HTTP_AUTHORIZATION='Token '+self.token.key)
        dep=self.client.post('/api/departement/', {'label':'Synthetic Engineering'},format='json')
        self.assertEqual(dep.status_code,201,dep.data)
        job=JobCategories.objects.create(label='Engineer')
        payload={'firstname':'Synthetic','lastname':'Employee','gender':'Male','marital_status':'Single',
          'date_of_birth':'1990-01-01','address':'Fictional','insurance_number':'DEMO-1','nbr_of_children':0,
          'email':'employee@example.invalid','phone_number':'0000000000','salary':1000,
          'job_categorie':job.pk,'departement':dep.data['id'],'emp_responsable':None}
        result=self.client.post('/api/employee/',payload,format='json')
        self.assertEqual(result.status_code,201,result.data)
        self.assertEqual(result.data['experiences'],[])
        self.assertEqual(result.data['diplomes'],[])
        payload['email']='bad@example.invalid'
        payload['salary']=-1
        self.assertEqual(self.client.post('/api/employee/',payload,format='json').status_code,400)
        self.assertEqual(Employee.objects.count(),1)
        invalid=self.client.patch('/api/departement/'+str(dep.data['id'])+'/',{'responsable_id':result.data['id']},format='json')
        self.assertEqual(invalid.status_code,400)
        self.assertIsNone(Departement.objects.get(pk=dep.data['id']).responsable)
